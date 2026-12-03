from __future__ import annotations

import contextlib
from decimal import Decimal
from pathlib import Path
from typing import Generator, Iterator, cast

from hexbytes import HexBytes

from derive_py._clients.rest.http.account import LightAccount
from derive_py._clients.rest.http.api import PrivateAPI, PublicAPI
from derive_py._clients.rest.http.block_trades import BlockTradeOperations
from derive_py._clients.rest.http.collateral import CollateralOperations
from derive_py._clients.rest.http.history import HistoryOperations
from derive_py._clients.rest.http.markets import MarketOperations
from derive_py._clients.rest.http.mmp import MMPOperations
from derive_py._clients.rest.http.orders import OrderOperations
from derive_py._clients.rest.http.positions import PositionOperations
from derive_py._clients.rest.http.rfq import RFQOperations
from derive_py._clients.rest.http.session import HTTPSession, request_timeout_override
from derive_py._clients.rest.http.subaccount import Subaccount
from derive_py._clients.rest.http.system import SystemOperations
from derive_py._clients.rest.http.vaults import VaultOperations
from derive_py._clients.utils import (
    is_account_not_found,
    load_client_config,
    make_auth,
    require_auth,
    require_subaccount_id,
)
from derive_py._web3 import ContractRegistry, Deposits, make_web3
from derive_py._web3.deposits import DepositStep
from derive_py.config import CONFIGS
from derive_py.data_types import (
    ChecksumAddress,
    ClientConfig,
    GasPriority,
    HTTPSessionConfig,
    LoggerType,
    MarginType,
    RiskUniverseID,
)
from derive_py.exceptions import CredentialsRequired, DeriveJSONRPCError
from derive_py.utils.logger import get_logger


class HTTPClient:
    """Synchronous HTTP client"""

    def __init__(
        self,
        client_config: ClientConfig,
        *,
        logger: LoggerType | None = None,
        session_config: HTTPSessionConfig | None = None,
    ):
        logger = logger if logger is not None else get_logger()
        w3 = make_web3(client_config.chain, rpc_endpoints=client_config.rpc_endpoints, logger=logger)

        self._auth = make_auth(client_config, w3=w3)
        self._config = CONFIGS[client_config.chain]
        self._subaccount_id = client_config.subaccount_id

        self._logger = logger
        self._session = HTTPSession(config=session_config, logger=self._logger)

        self._public_api = PublicAPI(session=self._session, config=self._config)
        self._private_api = (
            PrivateAPI(session=self._session, config=self._config, auth=self._auth) if self._auth else None
        )

        self._markets = MarketOperations(public_api=self._public_api, logger=self._logger)
        self._system = SystemOperations(public_api=self._public_api, logger=self._logger)

        self._light_account: LightAccount | None = None
        self._subaccounts: dict[int, Subaccount] = {}

        self._contract_registry = ContractRegistry(w3=w3, chain=client_config.chain)
        self._deposits = Deposits(self._contract_registry, w3=w3, logger=self._logger)

    @classmethod
    def from_env(
        cls,
        session_key_path: Path | None = None,
        env_file: Path | None = None,
    ) -> HTTPClient:
        """Create the HTTPClient instance."""

        return cls(load_client_config(session_key_path=session_key_path, env_file=env_file))

    def connect(self) -> None:
        """Connect to Derive, fetch and cache market instruments, and with a signer load the account.

        A wallet with no Derive account yet is not an error: its first deposit creates one.
        """

        self._session.open()

        if self._auth is not None:
            self._light_account = self._try_instantiate_account()
        self._markets.fetch_all_instruments(expired=False)
        self._markets.get_risk_universes()  # cache risk universes

        if self._light_account is None or self._subaccount_id is None:
            return

        subaccount_ids = self._light_account.state.subaccount_ids
        if self._subaccount_id not in subaccount_ids:
            self._logger.warning(
                f"Subaccount {self._subaccount_id} does not exist for wallet {self._light_account.address}. "
                f"Available subaccounts: {subaccount_ids}"
            )
            return

        subaccount = self._instantiate_subaccount(self._subaccount_id)
        self._subaccounts[subaccount.id] = subaccount

    def disconnect(self) -> None:
        """Close the underlying session and clear cached state. Idempotent."""

        self._session.close()
        self._light_account = None
        self._subaccounts.clear()
        self._markets._erc20_instruments_cache.clear()
        self._markets._perp_instruments_cache.clear()
        self._markets._option_instruments_cache.clear()
        self._markets._risk_universes_cache.clear()

    def _instantiate_account(self) -> LightAccount:
        return LightAccount.from_api(
            auth=require_auth(self._auth),
            config=self._config,
            logger=self._logger,
            public_api=self._public_api,
            private_api=self.private_api,
        )

    def _try_instantiate_account(self) -> LightAccount | None:
        try:
            return self._instantiate_account()
        except DeriveJSONRPCError as e:
            if not is_account_not_found(e):
                raise
            self._logger.info(
                f"Wallet {require_auth(self._auth).wallet} has no Derive account yet; a deposit creates one."
            )
            return None

    def _instantiate_subaccount(self, subaccount_id: int) -> Subaccount:
        return Subaccount.from_api(
            subaccount_id=subaccount_id,
            auth=require_auth(self._auth),
            config=self._config,
            logger=self._logger,
            markets=self._markets,
            system=self._system,
            deposits=self._deposits,
            public_api=self._public_api,
            private_api=self.private_api,
        )

    @property
    def logger(self) -> LoggerType:
        return self._logger

    @property
    def public_api(self) -> PublicAPI:
        """Direct access to the public API for requests."""

        return self._public_api

    @property
    def private_api(self) -> PrivateAPI:
        """Direct access to the private API for requests. Needs a signer."""

        if self._private_api is None:
            raise CredentialsRequired("private_api needs a signer: set session_key and wallet in ClientConfig.")
        return self._private_api

    @property
    def account(self) -> LightAccount:
        """Get the LightAccount instance (this is not a web3 contract instance)."""

        if self._light_account is None:
            self._light_account = self._instantiate_account()
        return self._light_account

    @property
    def active_subaccount(self) -> Subaccount:
        """Get the currently active subaccount."""

        subaccount_id = require_subaccount_id(self._subaccount_id)
        if (subaccount := self._subaccounts.get(subaccount_id)) is None:
            subaccount = self.fetch_subaccount(subaccount_id=subaccount_id)
        return subaccount

    def plan_deposit_to_new_subaccount(
        self,
        *,
        risk_universe_id: RiskUniverseID,
        margin_type: MarginType,
        asset_name: str,
        amount: Decimal,
        gas_priority: GasPriority = GasPriority.MEDIUM,
    ) -> Iterator[DepositStep]:
        """Yield a lazily-built sequence of DepositStep for depositing into a NEW subaccount."""

        auth = require_auth(self._auth)
        risk_universes = self._markets._risk_universes_cache or self._markets.get_risk_universes()

        return self._deposits.plan_new_subaccount(
            risk_universes=risk_universes,
            risk_universe_id=risk_universe_id,
            margin_type=margin_type,
            asset_name=asset_name,
            amount=amount,
            from_address=ChecksumAddress(auth.account.address),
            owner=auth.wallet,
            private_key=cast(HexBytes, auth.account.key).to_0x_hex(),
            gas_priority=gas_priority,
        )

    def fetch_subaccount(self, subaccount_id: int) -> Subaccount:
        """Fetch a subaccount from API and cache it."""

        self._subaccounts[subaccount_id] = self._instantiate_subaccount(subaccount_id)
        return self._subaccounts[subaccount_id]

    def fetch_subaccounts(self) -> list[Subaccount]:
        """Fetch subaccounts from API and cache them."""

        account_subaccounts = self.account.get_subaccounts()
        return sorted(self.fetch_subaccount(sid) for sid in account_subaccounts.subaccount_ids)

    @property
    def cached_subaccounts(self) -> list[Subaccount]:
        """Get all cached subaccounts."""

        return sorted(self._subaccounts.values())

    @property
    def markets(self) -> MarketOperations:
        """Access market data and instruments."""

        return self._markets

    @property
    def system(self) -> SystemOperations:
        """Access system operations."""

        return self._system

    @property
    def collateral(self) -> CollateralOperations:
        """Manage collateral and margin."""

        return self.active_subaccount.collateral

    @property
    def orders(self) -> OrderOperations:
        """Place and manage orders."""

        return self.active_subaccount.orders

    @property
    def positions(self) -> PositionOperations:
        """View and manage positions."""

        return self.active_subaccount.positions

    @property
    def rfq(self) -> RFQOperations:
        """Request for quote operations."""

        return self.active_subaccount.rfq

    @property
    def block_trades(self) -> BlockTradeOperations:
        """Block trade operations: sign, propose, accept, check and settle."""

        return self.active_subaccount.block_trades

    @property
    def history(self) -> HistoryOperations:
        """Historical records for the ACTIVE SUBACCOUNT. For wallet-wide history use `client.account.history`."""

        return self.active_subaccount.history

    @property
    def mmp(self) -> MMPOperations:
        """Market maker protection settings."""

        return self.active_subaccount.mmp

    @property
    def vaults(self) -> VaultOperations:
        """Vault operations."""

        return self.active_subaccount.vaults

    @contextlib.contextmanager
    def timeout(self, seconds: float) -> Generator[None, None, None]:
        """Temporarily override the request timeout for calls in this context."""

        with request_timeout_override(seconds):
            yield

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()
