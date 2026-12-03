import pytest

from derive_py._clients.rest.http.client import HTTPClient
from derive_py.data_types.generated_models import Vault
from tests.conftest import ENV_TEMPLATE, fresh_wallet_client_config, public_client_config


@pytest.fixture(scope="session")
def client_admin_wallet():
    """
    Client connected to a wallet where the session key is the owner.
    Full authority over the wallet is available, allowing owner-level operations.
    """

    client = HTTPClient.from_env(env_file=ENV_TEMPLATE)
    client.connect()
    yield client
    client.orders.cancel_all()
    client.rfq.cancel_batch_rfqs()
    client.rfq.cancel_batch_quotes()
    client.disconnect()


@pytest.fixture
def any_vault(client_admin_wallet) -> Vault:
    """Any open vault on the exchange, curated by this wallet or not.

    Prefers an open one we curate: a curator may also hold shares in their own
    vault, so one fixture covers both roles. A curated vault can be closed, and
    a closed vault refuses deposits. Skips rather than fails on an exchange
    with no open vault, so a clean environment does not look like a broken client.
    """

    for subaccount_id in client_admin_wallet.vaults.list_curated().subaccount_ids:
        vault = client_admin_wallet.vaults.get(vault_subaccount_id=subaccount_id)
        if not vault.protocol.closed:
            return vault

    listed = client_admin_wallet.vaults.list_all(page=1, page_size=50).vaults
    for vault in listed:
        if not vault.whitelist_only and not vault.protocol.closed:
            return vault
    pytest.skip(f"no open vault on this environment ({len(listed)} listed)")


@pytest.fixture
def curated_vault(client_admin_wallet) -> int:
    """A vault this wallet curates.

    Required for the settle-queue reads and for anything acting as the vault
    subaccount. Creating one is irreversible, one-shot, and costs the seed
    deposit plus the creation fee, so this skips instead.
    """

    curated = client_admin_wallet.vaults.list_curated().subaccount_ids
    if not curated:
        pytest.skip("this wallet curates no vault; create one with --create-vault on the capture script")
    return curated[0]


@pytest.fixture(params=["subaccount", "wallet"])
def history_scope(request, client_admin_wallet):
    """Owner of a HistoryOperations namespace: the active Subaccount
    (subaccount-scoped history) or the LightAccount (wallet-scoped history)."""

    if request.param == "wallet":
        return client_admin_wallet.account
    return client_admin_wallet.active_subaccount


@pytest.fixture(scope="session")
def client_public():
    """Client with no signer: public data only."""

    client = HTTPClient(public_client_config())
    client.connect()
    yield client
    client.disconnect()


@pytest.fixture(scope="session")
def client_fresh_wallet():
    """Client signing for a wallet with no Derive account, as before a first deposit."""

    client = HTTPClient(fresh_wallet_client_config())
    client.connect()
    yield client
    client.disconnect()
