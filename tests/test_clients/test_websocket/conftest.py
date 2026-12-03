import asyncio
import contextlib

import pytest
import pytest_asyncio

from derive_py._clients.websockets.client import WebSocketClient
from derive_py.data_types import ConnectionState
from tests.conftest import ENV_TEMPLATE, fresh_wallet_client_config, public_client_config

SHARED_CLIENTS = ("client_admin_wallet", "client_public", "client_fresh_wallet")
RECONNECT_WAIT_SEC = 30.0


async def _until_reconnected(client: WebSocketClient) -> None:
    while client.connection_state is ConnectionState.RECONNECTING:
        await asyncio.sleep(0.1)


@pytest_asyncio.fixture(autouse=True)
async def _reconnected(request: pytest.FixtureRequest) -> None:
    """Let a dropped shared client reconnect before the next test uses it.

    The session event loop only runs during async tests, so a reconnect started
    by a drop stalls through rerun delays and sync tests, and its handshake times
    out on resume. Waiting here, with the loop running, lets it finish: a drop
    then costs the one test that hit it a rerun, not every test after it.
    """

    for name in SHARED_CLIENTS:
        if name in request.fixturenames:
            client: WebSocketClient = request.getfixturevalue(name)
            with contextlib.suppress(TimeoutError):
                await asyncio.wait_for(_until_reconnected(client), RECONNECT_WAIT_SEC)


@pytest_asyncio.fixture(scope="session")
async def client_admin_wallet():
    """
    Client connected to a wallet where the session key is the owner.
    Full authority over the wallet is available, allowing owner-level operations.
    """
    client = WebSocketClient.from_env(env_file=ENV_TEMPLATE)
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

    client = WebSocketClient(public_client_config())
    await client.connect()
    yield client
    await client.disconnect()


@pytest_asyncio.fixture(scope="session")
async def client_fresh_wallet():
    """Client signing for a wallet with no Derive account, as before a first deposit."""

    client = WebSocketClient(fresh_wallet_client_config())
    await client.connect()
    yield client
    await client.disconnect()
