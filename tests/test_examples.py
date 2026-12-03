import os
import subprocess
import sys
from pathlib import Path

import pytest
from dotenv import dotenv_values

from tests.conftest import ENV_TEMPLATE

EXAMPLES_DIR = Path(__file__).parent.parent / "examples"
SCRIPTS = sorted(EXAMPLES_DIR.glob("*.py"))
TIMEOUT = 120

# Examples read their credentials from a .env in the working directory, which
# nothing in the test run creates. The template's values are passed in instead,
# and since load_dotenv does not override what is already set, a local .env
# cannot change which account the examples run against.
#
# Examples carry realistic settlement waits. Here we only need them to reach
# the wait and carry on, not to sit through one.
ENV = {
    **os.environ,
    **{key: value for key, value in dotenv_values(ENV_TEMPLATE).items() if value is not None},
    "DERIVE_EXAMPLE_TIMEOUT_SEC": "5",
}


@pytest.mark.live
@pytest.mark.parametrize("script", SCRIPTS, ids=[p.name for p in SCRIPTS])
def test_script_runs(script: Path):
    # DEVNULL, or the child inherits pytest's terminal, isatty() is true, and
    # the example blocks on its confirmation prompt until the timeout.
    result = subprocess.run(
        [sys.executable, script], capture_output=True, text=True, timeout=TIMEOUT, stdin=subprocess.DEVNULL, env=ENV
    )

    # The shared test account's daily RFQ allowance is spent by anyone holding
    # its public credentials. The child's traceback is the only record of the
    # refusal across the process boundary, and its data names the limit.
    if result.returncode != 0 and '"daily_rfq_limit"' in result.stderr:
        pytest.skip(f"{script.name}: daily RFQ limit reached on the shared test account")

    err_msg = f"Script failed with exit code {result.returncode}\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
    assert result.returncode == 0, err_msg
