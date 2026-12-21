TOML_FILE := pyproject.toml
MASTER_BRANCH := main
DEV_BRANCH := dev

# The osv-scanner shell.nix's nixpkgs provides, which CI installs as the same release.
# Bumping nixpkgs can move it: `make audit` refuses until this follows.
OSV_SCANNER_VERSION := 2.3.3
OSV_SCANNER_SHA256 := 777b4bb7ddd10bdcc8a1aa398d37d05e91e866e7586f9cff3fca2f72b8153033

VERSION := $(shell sed -n 's/^version *= *"\(.*\)"/\1/p' $(TOML_FILE))

.PHONY: dev-version
dev-version:
	@set -e; \
	git fetch origin $(MASTER_BRANCH); \
	CURRENT_VERSION=$$(sed -n 's/^version *= *"\(.*\)"/\1/p' $(TOML_FILE)); \
	MASTER_VERSION=$$(git show origin/$(MASTER_BRANCH):$(TOML_FILE) \
		| sed -n 's/^version *= *"\(.*\)"/\1/p'); \
	echo "dev version:    $$CURRENT_VERSION"; \
	echo "master version: $$MASTER_VERSION"; \
	if [ "$$CURRENT_VERSION" != "$$MASTER_VERSION" ]; then \
		echo "dev has already been versioned; nothing to do."; \
		exit 0; \
	fi; \
	NEW_VERSION=$$(echo "$$CURRENT_VERSION" \
		| awk -F. '{printf "%d.%d.%d", $$1, $$2, $$3+1}'); \
	echo "Bumping $$CURRENT_VERSION -> $$NEW_VERSION"; \
	sed -i.bak \
		's/^version *= *".*"/version = "'"$$NEW_VERSION"'"/' \
		$(TOML_FILE); \
	rm -f $(TOML_FILE).bak; \
	poetry lock; \
	git add $(TOML_FILE) poetry.lock; \
	git commit -m "Bump version to v$$NEW_VERSION"; \
	git push origin HEAD:$(DEV_BRANCH)

.PHONY: release
release:
	@set -e; \
	VERSION=$$(sed -n 's/^version *= *"\(.*\)"/\1/p' $(TOML_FILE)); \
	echo "Releasing v$$VERSION"; \
	git tag -a "v$$VERSION" -m "Release v$$VERSION"; \
	git push origin "v$$VERSION"; \
	gh release create "v$$VERSION" \
		--title "v$$VERSION" \
		--notes "Release v$$VERSION"


.PHONY: install
install:
	@echo "📦 Installing dependencies..."
	poetry install
	@$(MAKE) -s hooks
	@echo "✅ Installation complete!"

.PHONY: hooks
hooks:
	@mkdir -p .git/hooks
	@cp scripts/hooks/* .git/hooks/ 2>/dev/null || true
	@chmod +x .git/hooks/*

.PHONY: clean
clean: clean-build clean-pyc clean-test clean-docs

.PHONY: clean-build
clean-build:
	rm -fr build/
	rm -fr dist/
	rm -fr .eggs/
	rm -fr deployments/build/
	rm -fr deployments/Dockerfiles/open_aea/packages
	rm -fr pip-wheel-metadata
	find . -name '*.egg-info' -exec rm -fr {} +
	find . -name '*.egg' -exec rm -fr {} +
	find . -name '*.svn' -exec rm -fr {} +
	find . -name '*.db' -exec rm -fr {} +
	rm -fr .idea .history
	rm -fr venv

.PHONY: clean-docs
clean-docs:
	rm -fr site
	rm -fr docs/reference

.PHONY: clean-pyc
clean-pyc:
	find . -name '*.pyc' -exec rm -f {} +
	find . -name '*.pyo' -exec rm -f {} +
	find . -name '__pycache__' -exec rm -fr {} +

.PHONY: clean-test
clean-test:
	rm -fr .tox/
	rm -f .coverage
	find . -name ".coverage*" -not -name ".coveragerc" -exec rm -fr "{}" \;
	rm -fr coverage.xml
	rm -fr htmlcov/
	rm -fr .hypothesis
	rm -fr .pytest_cache
	rm -fr .mypy_cache/
	find . -name 'log.txt' -exec rm -fr {} +
	find . -name 'log.*.txt' -exec rm -fr {} +

# plow through requests when TOO MANY REQUESTS error is returned the brutal way (not bucket)
.PHONY: tests
tests:
	poetry run pytest tests -vv --reruns 2 --reruns-delay 10

.PHONY: fmt
fmt:
	poetry run ruff format tests derive_py examples benchmarks scripts
	poetry run ruff check tests derive_py examples benchmarks scripts --fix

.PHONY: lint
lint:
	poetry run ruff check tests derive_py examples benchmarks scripts


.PHONY: docs
docs: clean-docs
	poetry run python scripts/sync-readme.py
	poetry run python scripts/generate-ref-pages.py
	poetry run mkdocs build --site-dir site


# The only targets that reach the network for the client's inputs are
# fetch-specs and download-abis. CI's checks run neither: they generate from
# the committed specs and ABIs, and .github/workflows/upstream.yaml runs both
# on a schedule to report when Derive's published ones differ.
SPEC_URL := https://docs.derive.xyz

# All three specs are fetched and parsed before any replaces its committed copy.
.PHONY: fetch-specs
fetch-specs:
	@set -e; \
	tmp=$$(mktemp -d); \
	trap 'rm -rf "$$tmp"' EXIT; \
	for spec in openapi.json:openapi.json websocket.asyncapi.json:websocket.json subscriptions.asyncapi.json:subscriptions.json; do \
		url="$(SPEC_URL)/$${spec%%:*}"; \
		echo "Fetching $$url"; \
		curl -sSfL --max-time 60 -o "$$tmp/raw" "$$url"; \
		poetry run python scripts/pretty-json.py < "$$tmp/raw" > "$$tmp/$${spec##*:}"; \
	done; \
	mv "$$tmp/openapi.json" "$$tmp/websocket.json" "$$tmp/subscriptions.json" specs/

.PHONY: generate-models
generate-models:
	poetry run python scripts/patch_spec.py specs/openapi.json
	poetry run python scripts/extract-asyncapi-schemas.py
	poetry run python scripts/generate_models.py
	poetry run ruff format derive_py/data_types/generated_models.py derive_py/data_types/channel_models.py
	poetry run ruff check --fix derive_py/data_types/generated_models.py derive_py/data_types/channel_models.py

.PHONY: generate-api
generate-api:
	python scripts/generate-api.py
	poetry run ruff format derive_py/_clients/
	poetry run ruff check --fix derive_py/_clients/

.PHONY: generate-rest-async-http
generate-rest-async-http:
	python scripts/generate-rest-async-http.py
	poetry run ruff format tests/test_clients/test_rest/test_async_http
	poetry run ruff check --fix tests/test_clients/test_rest/test_async_http

.PHONY: sync-ws-tests
sync-ws-tests:
	@echo "Syncing http tests -> websocket tests"
	@rsync -av --no-perms --omit-dir-times \
		--exclude='__init__.py' \
		--exclude='conftest.py' \
		--exclude='test_api.py' \
		--exclude='test_session.py' \
		--exclude='__pycache__/' \
		tests/test_clients/test_rest/test_async_http/ \
		tests/test_clients/test_websocket/
	@echo "Done."

.PHONY: download-abis
download-abis:
	@echo "Downloading ABIs..."
	poetry run python scripts/download-abis.py

.PHONY: codegen-all
codegen-all: generate-models generate-api generate-rest-async-http sync-ws-tests fmt lint

.PHONY: typecheck
typecheck:
	poetry run pyright derive_py tests examples benchmarks

.PHONY: deptry
deptry:
	poetry run deptry derive_py

.PHONY: audit
audit:
	@command -v osv-scanner > /dev/null || { echo "osv-scanner is not on PATH: the nix shell provides $(OSV_SCANNER_VERSION)" >&2; exit 1; }
	@osv-scanner --version | grep -qx 'osv-scanner version: $(OSV_SCANNER_VERSION)' || { \
		echo "osv-scanner is $$(osv-scanner --version | head -1), not $(OSV_SCANNER_VERSION): keep shell.nix and OSV_SCANNER_VERSION in step" >&2; exit 1; }
	osv-scanner scan source --lockfile=poetry.lock

# CI only, whose runner has no nix shell: the same release, checked by sha256, onto the job's PATH.
.PHONY: install-osv-scanner
install-osv-scanner:
	@set -e; \
	if [ -z "$${CI:-}" ]; then echo "install-osv-scanner: CI only; here the nix shell provides osv-scanner"; exit 0; fi; \
	dir="$${RUNNER_TEMP:?}/osv-scanner"; \
	mkdir -p "$$dir"; \
	curl -sSfL -o "$$dir/osv-scanner" \
		"https://github.com/google/osv-scanner/releases/download/v$(OSV_SCANNER_VERSION)/osv-scanner_linux_amd64"; \
	echo "$(OSV_SCANNER_SHA256)  $$dir/osv-scanner" | sha256sum -c --quiet -; \
	chmod +x "$$dir/osv-scanner"; \
	echo "$$dir" >> "$$GITHUB_PATH"


# A file codegen or download-abis wrote but nobody committed is a difference too,
# which git diff does not show.
.PHONY: check_diff
check_diff:
	@git diff --exit-code
	@untracked=$$(git ls-files --others --exclude-standard -- derive_py tests specs); \
	if [ -n "$$untracked" ]; then echo "Not committed:"; echo "$$untracked"; exit 1; fi

.PHONY: demo
demo:
	poetry run bash scripts/demos/all.sh

.PHONY: all
all: codegen-all fmt lint deptry audit typecheck docs tests
