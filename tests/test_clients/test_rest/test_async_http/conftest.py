import pytest
import pytest_asyncio

from derive_py._clients.rest.async_http.client import AsyncHTTPClient
from tests.conftest import ENV_TEMPLATE, fresh_wallet_client_config, public_client_config


@pytest_asyncio.fixture(scope="session")
async def client_admin_wallet():
    """
    Client connected to a wallet where the session key is the owner.
    Full authority over the wallet is available, allowing owner-level operations.
    """
    client = AsyncHTTPClient.from_env(env_file=ENV_TEMPLATE)
    await client.connect()
    yield client
    await client.orders.cancel_all()
    await client.rfq.cancel_batch_rfqs()
    await client.rfq.cancel_batch_quotes()
    await client.disconnect()


@pytest.fixture(params=["subaccount", "wallet"])
def history_scope(request, client_admin_wallet):
    """Owner of a HistoryOperations namespace: the active Subaccount
    (subaccount-scoped history) or the LightAccount (wallet-scoped history)."""

    if request.param == "wallet":
        return client_admin_wallet.account
    return client_admin_wallet.active_subaccount


@pytest_asyncio.fixture(scope="session")
async def client_public():
    """Client with no signer: public data only."""

    client = AsyncHTTPClient(public_client_config())
    await client.connect()
    yield client
    await client.disconnect()


@pytest_asyncio.fixture(scope="session")
async def client_fresh_wallet():
    """Client signing for a wallet with no Derive account, as before a first deposit."""

    client = AsyncHTTPClient(fresh_wallet_client_config())
    await client.connect()
    yield client
    await client.disconnect()
