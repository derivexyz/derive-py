"""Auto-generated API classes"""

from derive_py._clients.rest.async_http.session import AsyncHTTPSession
from derive_py._clients.rest.endpoints import PrivateEndpoints, PublicEndpoints
from derive_py._clients.utils import AuthContext, decode_envelope, decode_result, encode_request
from derive_py.config import PUBLIC_HEADERS
from derive_py.data_types import ChainConfig
from derive_py.data_types.generated_models import (
    AcceptBlockProposalRequest,
    AggregatedOrdersResult,
    AggregatedTriggerOrdersResult,
    BatchOrderRequest,
    BatchOrderResponse,
    BlockProposalGetPublicResponse,
    BlockProposalGetResponse,
    BlockProposalPrivateResponse,
    BlockProposalResultPublic,
    BlockTradeExecuteResponse,
    BlockTradeHistoryResponse,
    BlockTradeSideCheckResponse,
    BurnSharesRequest,
    CancelAlgoOrderRequest,
    CancelAllAlgoOrdersRequest,
    CancelAllRequest,
    CancelAllTriggerOrdersRequest,
    CancelBatchQuotesRequest,
    CancelBatchResult,
    CancelBatchRfqsRequest,
    CancelBatchRfqsResponse,
    CancelBlockProposalRequest,
    CancelByInstrumentRequest,
    CancelByInstrumentResponse,
    CancelByLabelRequest,
    CancelByLabelResponse,
    CancelByNonceRequest,
    CancelByNonceResponse,
    CancelOrderRequest,
    CancelQuoteRequest,
    CancelRfqRequest,
    CancelTriggerOrderRequest,
    CancelVaultRequestRequest,
    ChangeSubaccountLabelRequest,
    CreateOrderRequest,
    CreateVaultRequest,
    Currency,
    DecodeActionRequest,
    DecodeActionResponse,
    DeleteSubaccountRequest,
    DeleteSubaccountResponse,
    DepositHistoryResult,
    EditSessionKeyRequest,
    EmptyRequest,
    ExecuteBlockTradeRequest,
    ExecuteQuoteRequest,
    ForceBurnRequest,
    FundingRateHistoryResult,
    GetAccountRequest,
    GetAlgoOrdersRequest,
    GetAllInstrumentsRequest,
    GetAllInstrumentsResponse,
    GetAllPortfoliosRequest,
    GetAllReferralCodesParams,
    GetBlockProposalsRequest,
    GetBlockTradeRequest,
    GetBlockTradesRequest,
    GetCollateralsRequest,
    GetCuratedVaultsRequest,
    GetCurrencyRequest,
    GetDepositHistoryRequest,
    GetErc20TransferHistoryRequest,
    GetFundingHistoryRequest,
    GetFundingRateHistoryRequest,
    GetIndexChartDataRequest,
    GetInstrumentRequest,
    GetInterestHistoryRequest,
    GetInterestRateHistoryRequest,
    GetLatestSignedFeedsRequest,
    GetLatestSignedFeedsResponse,
    GetLiquidationHistoryRequest,
    GetLiveBurnRequestsRequest,
    GetLiveIncidentsParams,
    GetLiveIncidentsResponse,
    GetLiveMintRequestsRequest,
    GetLiveVaultRequestsRequest,
    GetMakerProgramScoresParams,
    GetMakerProgramScoresResponse,
    GetMakerProgramsParams,
    GetMakerRfqHistoryRequest,
    GetMarginResponse,
    GetOnchainActionHistoryParams,
    GetOnchainActionHistoryResponse,
    GetOpenOrdersRequest,
    GetOptionSettlementHistoryParams,
    GetOptionSettlementPricesRequest,
    GetOrderHistoryRequest,
    GetOrderRequest,
    GetPendingDepositsParams,
    GetPendingDepositsResult,
    GetPerpImpactTwapRequest,
    GetPositionsRequest,
    GetPublicTradeHistoryRequest,
    GetQuotesRequest,
    GetReferralPerformanceParams,
    GetReferralPerformanceResult,
    GetRfqsRequest,
    GetShareholderVaultsRequest,
    GetSubaccountRequest,
    GetSubaccountsRequest,
    GetSubaccountValueHistoryRequest,
    GetTickerRequest,
    GetTickersRequest,
    GetTickersResponse,
    GetTradeHistoryRequest,
    GetTradingviewChartDataRequest,
    GetTransactionParams,
    GetTransactionResult,
    GetTriggerOrdersRequest,
    GetVaultActionHistoryRequest,
    GetVaultPerformanceHistoryRequest,
    GetVaultRequest,
    GetVaultRequestHistoryRequest,
    GetVaultSharesRequest,
    GetVaultsRequest,
    GetWalletsFromSessionKeyRequest,
    GetWithdrawAddressesParams,
    GetWithdrawAddressesResult,
    GetWithdrawalHistoryRequest,
    IndexCandle,
    Instrument,
    InterestHistoryResult,
    InterestRateHistoryResult,
    InvalidateBlockTradeSignatureRequest,
    LiquidationHistoryResult,
    MarginWatchRequest,
    MintSharesRequest,
    MmpConfigResult,
    MmpScopeRequest,
    MultipleVaultRequestsResponse,
    OffchainAckResponse,
    OptionSettlementHistoryResponse,
    OptionSettlementPricesResult,
    Order,
    OrderCreatedResponse,
    OrderDebugResponse,
    OrderQuoteRequest,
    OrderQuoteResponse,
    PaginatedBlockTradesResult,
    PaginatedOrdersResult,
    PaginatedTradesResult,
    PaginatedVaultActionHistory,
    PaginatedVaultRequestHistory,
    PendingDepositBridgeOrigin,
    PerpImpactTwapResult,
    PerpSettlementHistoryResponse,
    PollQuotesRequest,
    PollRfqsRequest,
    PrivateChangeSubaccountLabelResponse,
    PrivateGetAccountResponse,
    PrivateGetCollateralsResponse,
    PrivateGetMarginRequest,
    PrivateGetPositionsResponse,
    PrivateGetSubaccountsResponse,
    PrivateLiquidateRequest,
    PrivateLiquidateResponse,
    PrivateSessionKeysResponse,
    PrivateSetSessionKeyResponse,
    PrivateTransferSpotExternalRequest,
    PrivateTransferSpotExternalResponse,
    PrivateTransferSpotRequest,
    PrivateTransferSpotResponse,
    PrivateWithdrawRequest,
    PrivateWithdrawResponse,
    ProgramResponse,
    PublicExecuteQuoteDebugRequest,
    PublicGetBlockProposalRequest,
    PublicGetBlockProposalsRequest,
    PublicGetLiveAuctionsResponse,
    PublicGetMarginRequest,
    PublicGetSubaccountsRequest,
    PublicGetWalletRequest,
    PublicGetWalletResponse,
    PublicGetWalletsFromSessionKeyResponse,
    PublicMarginWatchResponse,
    PublicSendQuoteDebugRequest,
    PublicTradesResult,
    PublicWithdrawDebugRequest,
    Quote,
    QuoteExecuteDebugResult,
    QuoteExecuteResponse,
    QuoteGetResponse,
    QuotePollResponse,
    QuoteReplaceResponse,
    QuoteSendDebugResult,
    RateLimitResult,
    Referrer,
    RegionStatusResponse,
    RegisterBridgeDepositParams,
    RegisterDepositAddressParams,
    RegisterDepositAddressResult,
    RegisterWithdrawAddressParams,
    RegisterWithdrawAddressResult,
    RejectDepositRequestRequest,
    ReplaceOrderRequest,
    ReplaceOrderResponse,
    ReplaceQuoteRequest,
    RequestVaultDepositRequest,
    RequestVaultWithdrawRequest,
    Rfq,
    RfqGetBestQuoteRequest,
    RfqGetBestQuoteResponse,
    RFQGetResponse,
    RFQPollResponse,
    RiskUniverse,
    SendBlockProposalRequest,
    SendQuoteRequest,
    SendRfqRequest,
    SessionKey,
    SessionKeysRequest,
    SetMmpConfigRequest,
    SetMmpConfigResponse,
    SetSessionKeyDebugResponse,
    SetSessionKeyRequest,
    SimulateBlockTradeRequest,
    Subaccount,
    SubaccountValueHistoryResult,
    TickerSlimSnapshot,
    TradingviewCandle,
    TransferHistoryResult,
    TransferPositionsDebugResponse,
    TransferPositionsRequest,
    TransferPositionsResponse,
    TransferSpotDebugResponse,
    TransferSpotExternalDebugResponse,
    UpdateVaultInfoRequest,
    UpdateWhitelistedRecipientsDebugResponse,
    UpdateWhitelistedRecipientsRequest,
    UpdateWhitelistedRecipientsResponse,
    Vault,
    VaultCancelResponse,
    VaultCreateResponse,
    VaultForceBurnResponse,
    VaultIdsResponse,
    VaultPerformanceHistoryResult,
    VaultRequestAckResponse,
    VaultSettleResponse,
    VaultSharesResponse,
    VaultsResponse,
    VerifyBlockTradeRequest,
    WithdrawalHistoryResult,
)

# ============================================================================
# RPC API Classes
# ============================================================================


class AsyncPublicRPC:
    """Async public RPC methods"""

    def __init__(self, session: AsyncHTTPSession, config: ChainConfig):
        self._session = session

        self._config = config
        self._endpoints = PublicEndpoints(config.base_url)

    @property
    def headers(self) -> dict:
        return PUBLIC_HEADERS

    async def get_margin(
        self,
        params: PublicGetMarginRequest,
    ) -> GetMarginResponse:
        """
        Calculates net initial and maintenance margin for a fully simulated portfolio
        under a chosen margin type (SM or PM2; market selects the currency a PM2 manager
        must cover), optionally with a further simulated state change layered on top.
        Values are net margin — mark-to-market value minus the requirement — so positive
        means healthy. Does not take open-order margin into account.
        """

        url = self._endpoints.get_margin
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetMarginResponse)

        return result

    async def get_subaccounts(
        self,
        params: PublicGetSubaccountsRequest,
    ) -> PrivateGetSubaccountsResponse:
        """
        Returns the wallet address and the sorted list of all subaccount IDs owned by
        that wallet. Yields an empty list if the wallet has no subaccounts. Public
        endpoint, no authentication required.
        """

        url = self._endpoints.get_subaccounts
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateGetSubaccountsResponse)

        return result

    async def get_wallet(
        self,
        params: PublicGetWalletRequest,
    ) -> PublicGetWalletResponse:
        """
        Returns the wallet address that owns `subaccount_id`; the reverse of
        `public/get_subaccounts`. Returns a subaccount-not-found error if the subaccount
        does not exist. The result can be up to 60 seconds old. Public endpoint, no
        authentication required.
        """

        url = self._endpoints.get_wallet
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PublicGetWalletResponse)

        return result

    async def get_wallets_from_session_key(
        self,
        params: GetWalletsFromSessionKeyRequest,
    ) -> PublicGetWalletsFromSessionKeyResponse:
        """
        Public lookup that returns the wallet addresses a given session key is
        registered to, sorted by expiry, with expired keys omitted. An optional scope
        filter narrows results to keys holding that off-chain scope; returns an error if
        no matching, unexpired keys exist.
        """

        url = self._endpoints.get_wallets_from_session_key
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PublicGetWalletsFromSessionKeyResponse)

        return result

    async def order_quote(
        self,
        params: OrderQuoteRequest,
    ) -> OrderQuoteResponse:
        """
        Public dry-run variant of order_quote that estimates fill price, fees, margin
        impact, projected order status and realized PnL for a prospective order without
        placing it, returning all values as decimal strings. Unlike private/order_quote
        it bypasses session scope checks, so it can be used to preview costs without
        account authentication.
        """

        url = self._endpoints.order_quote
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, OrderQuoteResponse)

        return result

    async def execute_quote_debug(
        self,
        params: PublicExecuteQuoteDebugRequest,
    ) -> QuoteExecuteDebugResult:
        """
        Public signing-preview helper that returns the taker's EIP-712 encoding
        artifacts (encoded data and hashes) plus the maker-side encoded legs and legs
        hash for a quote execution a client is about to sign. It does not verify
        signatures, persist anything, or execute the trade; use it to construct and
        check the exact payload before calling private/execute_quote.
        """

        url = self._endpoints.execute_quote_debug
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, QuoteExecuteDebugResult)

        return result

    async def get_block_proposal(
        self,
        params: PublicGetBlockProposalRequest,
    ) -> BlockProposalResultPublic:
        """
        Returns one block proposal by its proposal_id, listed or not, in the
        public/get_block_proposals shape. It never shows a wallet, a subaccount or a
        signature. A proposal stays readable for some time after it ends, with its final
        status. A proposal with a recipient_wallet is not returned: its maker and its
        recipient read it with private/get_block_proposals. Fails with
        block_proposal_not_found (11117) if no proposal has that id, or if the proposal
        has a recipient_wallet.
        """

        url = self._endpoints.get_block_proposal
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, BlockProposalResultPublic)

        return result

    async def get_block_proposals(
        self,
        params: PublicGetBlockProposalsRequest,
    ) -> BlockProposalGetPublicResponse:
        """
        Returns the listed block proposals: those that have not ended, then those that
        ended recently. Each group has the most recently updated first. Pass currency to
        return the proposals of one currency. Each proposal shows the maker's direction,
        the priced legs, its status and expires_at_sec. It never shows a wallet, a
        subaccount or a signature. Accept an open proposal with
        private/accept_block_proposal.
        """

        url = self._endpoints.get_block_proposals
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, BlockProposalGetPublicResponse)

        return result

    async def send_quote_debug(
        self,
        params: PublicSendQuoteDebugRequest,
    ) -> QuoteSendDebugResult:
        """
        Public signing-preview helper that returns the EIP-712 encoding artifacts
        (encoded data, its hash, the action hash, and the typed-data hash) for a maker
        quote a client is about to sign. It does not verify signatures, persist
        anything, or place a quote; use it to construct and check the exact payload to
        sign before calling private/send_quote.
        """

        url = self._endpoints.send_quote_debug
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, QuoteSendDebugResult)

        return result

    async def get_liquidation_history(
        self,
        params: GetLiquidationHistoryRequest,
    ) -> LiquidationHistoryResult:
        """
        Returns a paginated history of liquidation auctions, newest first, for a single
        subaccount or across all of them, optionally bounded by a start/end timestamp
        window over the auction start. Each entry gives the auctioned subaccount,
        whether the auction was solvent or insolvent, the fee charged at start, the
        start and end timestamps, and the bids that filled it with the fraction of the
        account each absorbed and the cash it moved.
        """

        url = self._endpoints.get_liquidation_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, LiquidationHistoryResult)

        return result

    async def get_live_auctions(
        self,
        params: EmptyRequest,
    ) -> PublicGetLiveAuctionsResponse:
        """
        Returns every liquidation auction open right now, each priced for a maximal bid
        at the moment of the response: the cash a bid would cost, the largest fraction
        of the account it could take, the account's mark-to-market value, the expected
        discount profit, and the balances on offer. Takes no parameters. This is the
        polling counterpart to the auctions.watch channel and carries the same values;
        both a solvent auction's price and the fraction on offer move with wall-clock
        and with the account's mark, so a quote is only good for the instant it was
        taken.
        """

        url = self._endpoints.get_live_auctions
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PublicGetLiveAuctionsResponse)

        return result

    async def margin_watch(
        self,
        params: MarginWatchRequest,
    ) -> PublicMarginWatchResponse:
        """
        Calculates the mark-to-market value and initial/maintenance margin for a given
        subaccount, with per-position and per-collateral breakdowns, computed from live
        feed data at request time. Margins use the subaccount's manager's params. Set
        is_delayed_liquidation to get them under the subaccount's delayed-liquidation
        override instead; the request is rejected for a subaccount without one.
        has_delayed_liquidation reports whether the subaccount has one. A maintenance
        margin below zero means the subaccount is flagged for liquidation.
        """

        url = self._endpoints.margin_watch
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PublicMarginWatchResponse)

        return result

    async def get_vault(
        self,
        params: GetVaultRequest,
    ) -> Vault:
        """
        Returns the full vault record — on-chain state plus curator metadata — for one
        vault subaccount id. Unauthenticated and read-only.
        """

        url = self._endpoints.get_vault
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, Vault)

        return result

    async def get_vault_action_history(
        self,
        params: GetVaultActionHistoryRequest,
    ) -> PaginatedVaultActionHistory:
        """
        Returns a vault's finalized deposit, withdrawal, fee-accrual, and cancel events
        — including NAV, share price, high-water mark, and the fee-share split across
        management, performance, curator, and protocol — at the vault level (per-holder
        position details are omitted). Inputs are the vault subaccount, an optional
        event_type filter, and pagination. Amounts and prices are decimal strings.
        Unauthenticated.
        """

        url = self._endpoints.get_vault_action_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PaginatedVaultActionHistory)

        return result

    async def get_vault_performance_history(
        self,
        params: GetVaultPerformanceHistoryRequest,
    ) -> VaultPerformanceHistoryResult:
        """
        Returns a time series of a vault's mark-to-market performance (NAV, share price,
        total and curator shares, high-water mark, optional benchmark) sampled hourly
        and downsampled to the requested resolution (1h, 8h, 24h, or 1wk). Supports
        optional from/to unix-second bounds and a limit (newest first, default 1000,
        capped at 10000). Values are decimal strings, with live prices nullable.
        Unauthenticated.
        """

        url = self._endpoints.get_vault_performance_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultPerformanceHistoryResult)

        return result

    async def get_vaults(
        self,
        params: GetVaultsRequest,
    ) -> VaultsResponse:
        """
        Returns every vault in the system, each paired with its subaccount id, paginated
        by page and page_size. Unauthenticated and read-only.
        """

        url = self._endpoints.get_vaults
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultsResponse)

        return result

    async def withdraw_debug(
        self,
        params: PublicWithdrawDebugRequest,
    ) -> dict:
        """
        Dry-run helper that returns the EIP-712 typed data and hashes that would be
        computed for the given withdrawal parameters, so clients can verify their own
        signing and hashing before submitting. Takes the same inputs as private/withdraw
        (subaccount, signer, nonce, amount, max fee, expiry, asset) but performs no
        state change and needs no signature.
        """

        url = self._endpoints.withdraw_debug
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, dict)

        return result

    async def get_onchain_action_history(
        self,
        params: GetOnchainActionHistoryParams,
    ) -> GetOnchainActionHistoryResponse:
        """
        Returns the lifecycle of onchain actions submitted via
        `OnchainActionManager.sol`. Public endpoint.

        Onchain actions are either applied directly or with a `fallback` flag. Each
        onchain action is affected by the `fallback` flag uniquely:

        - Deposits: sequencer moved the deposit into the `fallback_subaccount`

        - SetSessionKey: no-op

        - Admin actions: no-op

        The onchain action can have several states:

        - `applied`: action was successfully applied by the sequencer

        - `applied_with_fallback`: action was applied by the sequencer with
        fallback=true

        - `instant_fallback`: action failed its initial attempt, will be re-submitted
        with fallback=true

        - `retry_then_fallback`: action failed its initial attempt, will be re-submitted
        with fallback=false until the retry budget is exceeded, then re-submitted with
        fallback=true

        - `never_escalate`: action failed its initial attempt but will retry until
        successful, never with fallback=true

        A failed attempt is recorded in `error_code`, `error_message` and `error_data`,
        and kept once the action is applied. `error_code` is a catalogued error code;
        `error_data` carries the specifics, and is null for an internal error.
        """

        url = self._endpoints.get_onchain_action_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetOnchainActionHistoryResponse)

        return result

    async def get_pending_deposits(
        self,
        params: GetPendingDepositsParams,
    ) -> GetPendingDepositsResult:
        """
        Returns deposits queued on L1 but not yet applied by the sequencer, indexed for
        a wallet and keyed by (tx_hash, log_index). Once a deposit is applied it moves
        to private/get_deposit_history; this endpoint covers the window in between.
        Public because a first-time depositor has no account (and thus no session key)
        until their deposit is applied. A deposit below the asset's minimum is donated
        to the security module and credits nothing: its entry reports
        `below_min_deposit: true`. A deposit address holding less than the minimum is
        not swept: its entries report status `below_min` until a later deposit brings
        the total over.
        """

        url = self._endpoints.get_pending_deposits
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetPendingDepositsResult)

        return result

    async def register_deposit_address(
        self,
        params: RegisterDepositAddressParams,
    ) -> RegisterDepositAddressResult:
        """
        A pre-requisite before using the `standard` deposit method as opposed to
        `direct` contract calls. Returns the deterministic on-chain deposit address for
        a wallet and records it so incoming deposits are watched and credited. Pass the
        wallet and optionally an existing subaccount id; when creating a new subaccount
        (subaccount omitted or 0) a non-zero manager_id is required. Repeated calls
        return the same cached address and keep it alive, while new registrations are
        rate limited per rolling window; unused addresses are dropped after 7 days.
        """

        url = self._endpoints.register_deposit_address
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, RegisterDepositAddressResult)

        return result

    async def decode_action(
        self,
        params: DecodeActionRequest,
    ) -> DecodeActionResponse:
        """
        Runs a hex-encoded Action.data payload through the exchange's own ABI decoder
        and returns either the decoded fields or the exact reason the bytes were
        rejected, naming the 32-byte word and the field that broke. Reach for this first
        when a request fails signature verification (14014): every other route encodes
        Action.data server-side, so a client whose encoder emits a bad word never sees a
        decode error - the hashes simply disagree. This is the only route a client's own
        bytes reach the decoder. Needs no auth and executes nothing.
        """

        url = self._endpoints.decode_action
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, DecodeActionResponse)

        return result

    async def getRateLimits(
        self,
        params: EmptyRequest,
    ) -> RateLimitResult:
        """
        Returns the caller's current remaining rate-limit allowances for the active
        connection, broken out into matching-request, non-matching-request, and per-
        endpoint buckets. On WebSocket connections it also includes the remaining
        connection allowance.
        """

        url = self._endpoints.getRateLimits
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, RateLimitResult)

        return result

    async def get_live_incidents(
        self,
        params: GetLiveIncidentsParams,
    ) -> GetLiveIncidentsResponse:
        """
        Returns every incident the exchange operators have declared and not yet
        resolved, each with its label, message, severity (low, medium or high), whether
        it was raised manually or by an automated monitor, and when it was raised. Takes
        no parameters. A resolved incident disappears from this list.
        """

        url = self._endpoints.get_live_incidents
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetLiveIncidentsResponse)

        return result

    async def get_region_status(
        self,
        params: EmptyRequest,
    ) -> RegionStatusResponse:
        """
        Returns the caller's IP address, its country code and a region status. The
        status is `geoblocked` if the exchange refuses private write requests from this
        region, and `ok` if not. A request from a sanctioned region fails with
        ofac_blocked (16002). Takes no parameters and requires no authentication.
        """

        url = self._endpoints.get_region_status
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, RegionStatusResponse)

        return result

    async def get_time(
        self,
        params: EmptyRequest,
    ) -> int:
        """
        Returns the current server time in milliseconds since the UNIX epoch. Takes no
        parameters and requires no authentication. Use it to align the timestamps and
        nonces bound into signed actions with the server clock.
        """

        url = self._endpoints.get_time
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, int)

        return result

    async def get_transaction(
        self,
        params: GetTransactionParams,
    ) -> GetTransactionResult:
        """
        Looks up the settlement lifecycle of a previously submitted operation by its
        operation UUID (op_uuid). Returns the operation's serialized data along with its
        batch status, settlement transaction hash, and any error log; the status is null
        until the operation has been picked up for settlement.
        """

        url = self._endpoints.get_transaction
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetTransactionResult)

        return result

    async def get_all_currencies(
        self,
        params: EmptyRequest,
    ) -> list[Currency]:
        """
        Returns detailed metadata for every configured currency, including supported
        instrument types, risk managers, spot price and 24h-ago price, SRM/portfolio
        margin collateral discounts, lending borrow/supply APYs, open-interest caps and
        utilization per manager, and protocol asset addresses. Currencies that exist but
        have no configured assets are omitted. Public endpoint, no authentication
        required.
        """

        url = self._endpoints.get_all_currencies
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, list[Currency])

        return result

    async def get_all_instruments(
        self,
        params: GetAllInstrumentsRequest,
    ) -> GetAllInstrumentsResponse:
        """
        Returns a paginated, name-descending list of full instrument definitions
        filtered by `instrument_type`, optional `currency` and optional
        `risk_universe_id`, with `page`/`page_size` (max 1000) controls and pagination
        metadata. For options, `expired` selects the listing: `false` returns live
        options, `true` returns only expired options. An option enters the expired
        listing up to a minute before it expires, so it does not drop out of both
        listings at expiry. Perps and spot ignore `expired`. An empty listing returns
        `instrument_not_found`; a page past the end returns the last page. An option's
        `settlement_price` here can lag settlement by a few minutes;
        `public/get_instrument` returns it at once. Public endpoint.
        """

        url = self._endpoints.get_all_instruments
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetAllInstrumentsResponse)

        return result

    async def get_all_live_instruments(
        self,
        params: EmptyRequest,
    ) -> list[str]:
        """
        Returns a sorted list of the names of every currently live instrument (active
        and within its scheduled activation window). Takes no parameters and returns
        names only, not full definitions. Public endpoint.
        """

        url = self._endpoints.get_all_live_instruments
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, list[str])

        return result

    async def get_currency(
        self,
        params: GetCurrencyRequest,
    ) -> Currency:
        """
        Returns the full detail record for one currency named by the required `currency`
        parameter: supported instrument types, risk managers, current and 24h spot
        price, margin collateral discounts, lending APYs and totals, per-manager open-
        interest caps and current OI, and protocol asset addresses. Returns a not-found
        error for unknown currencies. Public endpoint.
        """

        url = self._endpoints.get_currency
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, Currency)

        return result

    async def get_funding_rate_history(
        self,
        params: GetFundingRateHistoryRequest,
    ) -> FundingRateHistoryResult:
        """
        Returns funding-rate OHLC candles for a perpetual instrument (`instrument_name`)
        over an optional `start_timestamp`/`end_timestamp` window (UTC milliseconds) at
        a `period` granularity (defaults to 1h; 60s up to 1w supported). Each candle
        carries open/high/low/close per-hour rates plus a `funding_rate` mirroring the
        close. Public endpoint.
        """

        url = self._endpoints.get_funding_rate_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, FundingRateHistoryResult)

        return result

    async def get_index_chart_data(
        self,
        params: GetIndexChartDataRequest,
    ) -> list[IndexCandle]:
        """
        Returns spot index OHLC candles for a `currency` between required
        `start_timestamp` and `end_timestamp` (UTC seconds) at the given `period`
        granularity (1m up to 1w). Each candle includes open/high/low/close and a
        `price` mirroring the close. The requested range is clamped to a maximum number
        of buckets. Public endpoint.
        """

        url = self._endpoints.get_index_chart_data
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, list[IndexCandle])

        return result

    async def get_instrument(
        self,
        params: GetInstrumentRequest,
    ) -> Instrument:
        """
        Returns the full public definition of one instrument named by `instrument_name`:
        type, activation window and active status, tick size, min/max/step amounts,
        maker/taker/base fee rates, pro-rata matching parameters, base/quote currencies,
        and type-specific details (option, perp, or spot). Expired options remain
        queryable by `instrument_name`. Public endpoint.
        """

        url = self._endpoints.get_instrument
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, Instrument)

        return result

    async def get_interest_rate_history(
        self,
        params: GetInterestRateHistoryRequest,
    ) -> InterestRateHistoryResult:
        """
        Returns lending borrow/supply APY OHLC candles for a `currency`'s pool over an
        optional time window (UTC milliseconds) at a `period` of 1h or larger (defaults
        to 1h; sub-hour periods are rejected). An optional `risk_universe_id` restricts
        to one pool; otherwise every universe's candles are returned, each tagged and
        carrying pool total supply/borrow. Public endpoint.
        """

        url = self._endpoints.get_interest_rate_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, InterestRateHistoryResult)

        return result

    async def get_latest_signed_feeds(
        self,
        params: GetLatestSignedFeedsRequest,
    ) -> GetLatestSignedFeedsResponse:
        """
        Returns the most recent oracle-signed feed data — spot, forward, volatility
        (SVI), rate, perp, and perpetual funding-rate feeds — each with signer addresses
        and signatures for on-chain submission. Optional `currency` and `expiry` filters
        narrow the result (use `expiry` 0 for the non-expiry feeds: spot, perp and
        funding); both default to all. Public endpoint.
        """

        url = self._endpoints.get_latest_signed_feeds
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetLatestSignedFeedsResponse)

        return result

    async def get_option_settlement_prices(
        self,
        params: GetOptionSettlementPricesRequest,
    ) -> OptionSettlementPricesResult:
        """
        Returns the settlement price for each settled option expiry of a `currency`,
        with the expiry date (YYYYMMDD), unix expiry timestamp, and price. Only already-
        settled expiries are returned. Unknown currencies return a not-found error.
        Public endpoint.
        """

        url = self._endpoints.get_option_settlement_prices
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, OptionSettlementPricesResult)

        return result

    async def get_perp_impact_twap(
        self,
        params: GetPerpImpactTwapRequest,
    ) -> PerpImpactTwapResult:
        """
        Returns TWAPs of the perp mid, ask impact and bid impact prices minus spot for a
        `currency` between `start_time` and `end_time` (unix seconds).
        """

        url = self._endpoints.get_perp_impact_twap
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PerpImpactTwapResult)

        return result

    async def get_risk_universes(
        self,
        params: EmptyRequest,
    ) -> list[RiskUniverse]:
        """
        Returns every risk universe (the isolated risk-containment boundaries trades
        never cross), each with its display name and description, its managers — at most
        one Standard (`SM`) and one Portfolio (`PM2`), each listing the derivative
        instruments it risk-prices and the collateral assets it accepts with their
        margin discounts and deposit metadata — and its Security Module. The one call
        that answers which universe and manager to choose: pick a universe, pick a
        manager in it, and pass its `manager_id` when depositing to a new subaccount
        (the accepted collateral entries carry the `asset` address for the deposit). The
        no-margin fallback universe (id 0) is included; it custodies dead-lettered
        deposits and lists no tradeable instruments. Public endpoint, no authentication
        required.
        """

        url = self._endpoints.get_risk_universes
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, list[RiskUniverse])

        return result

    async def get_ticker(
        self,
        params: GetTickerRequest,
    ) -> TickerSlimSnapshot:
        """
        Returns the latest ticker snapshot for a single instrument named by
        `instrument_name`. The payload matches the data of a
        `ticker_slim.{instrument}.{interval}` subscription update (mark/index prices,
        best bid/ask, sizes, greeks, and related fields). Returns an error if no ticker
        is available. Public endpoint.
        """

        url = self._endpoints.get_ticker
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, TickerSlimSnapshot)

        return result

    async def get_tickers(
        self,
        params: GetTickersRequest,
    ) -> GetTickersResponse:
        """
        Returns a map of instrument name to latest ticker snapshot for an
        `instrument_type`. Options require both `currency` and an 8-digit `expiry_date`
        (YYYYMMDD); perps and spot accept an optional `currency` (omit to fetch all
        currencies) and reject `expiry_date`. Public endpoint.
        """

        url = self._endpoints.get_tickers
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetTickersResponse)

        return result

    async def get_trade_history(
        self,
        params: GetPublicTradeHistoryRequest,
    ) -> PublicTradesResult:
        """
        Returns paginated, anonymized trades with optional filters: `trade_id` (a UUID,
        which overrides all other filters), `instrument_name`, `instrument_type`
        (erc20/option/perp), `currency`, `subaccount_id`, `batch_status` (a batch-status
        name; unset returns trades in every batch state), and
        `from_timestamp`/`to_timestamp`. Without `trade_id`, `subaccount_id` or
        `instrument_name`, or whenever `batch_status` is set, the window is limited to
        the 30 days ending at `to_timestamp` (or now). Each trade is enriched with its
        settlement status and transaction hash. A block trade does not show who traded
        it: `wallet` is the zero address, and `subaccount_id`, `realized_pnl` and
        `realized_pnl_excl_fees` are 0. The `subaccount_id` filter does not return block
        trades. Public endpoint.
        """

        url = self._endpoints.get_trade_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PublicTradesResult)

        return result

    async def get_tradingview_chart_data(
        self,
        params: GetTradingviewChartDataRequest,
    ) -> list[TradingviewCandle]:
        """
        Returns traded-price OHLCV candles for an `instrument_name` between required
        `start_timestamp` and `end_timestamp` (UTC seconds) at the given `period` (1m up
        to 1w), aggregated from executed trade history. Each candle includes
        open/high/low/close prices plus USD and contract volume, formatted for charting.
        Public endpoint.
        """

        url = self._endpoints.get_tradingview_chart_data
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, list[TradingviewCandle])

        return result

    async def get_maker_program_scores(
        self,
        params: GetMakerProgramScoresParams,
    ) -> GetMakerProgramScoresResponse:
        """
        Returns the wallet-level score breakdown for one maker-program epoch, including
        square-rooted coverage and quality components, traded-volume multiplier, holder
        boost, volume, and epoch totals.
        """

        url = self._endpoints.get_maker_program_scores
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetMakerProgramScoresResponse)

        return result

    async def get_maker_programs(
        self,
        params: GetMakerProgramsParams,
    ) -> list[ProgramResponse]:
        """
        Returns every maker-program epoch, including historical epochs, with its asset
        and currency scope, minimum eligible notional, timestamps, and reward-token
        amounts. Takes no parameters.
        """

        url = self._endpoints.get_maker_programs
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, list[ProgramResponse])

        return result

    async def get_all_referral_codes(
        self,
        params: GetAllReferralCodesParams,
    ) -> list[Referrer]:
        """
        Returns every registered referral code along with the owner's wallet address
        and, when configured, the wallet that receives referral rewards. Takes no
        parameters.
        """

        url = self._endpoints.get_all_referral_codes
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, list[Referrer])

        return result

    async def get_referral_performance(
        self,
        params: GetReferralPerformanceParams,
    ) -> GetReferralPerformanceResult:
        """
        Returns broker-program referral performance for a referral code, identified
        either by the code itself or by the referrer's wallet, over a requested time
        window (start_ms to end_ms, capped at 28 days). The response includes total
        notional volume, referred fees, fee rewards, builder fees collected, the
        applicable fee-share percentage, and a per-role/currency/instrument-type
        breakdown, all as decimal strings.
        """

        url = self._endpoints.get_referral_performance
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetReferralPerformanceResult)

        return result


class AsyncPrivateRPC:
    """Async private RPC methods"""

    def __init__(self, session: AsyncHTTPSession, config: ChainConfig, auth: AuthContext):
        self._session = session

        self._config = config
        self._auth = auth
        self._endpoints = PrivateEndpoints(config.base_url)

    @property
    def headers(self) -> dict:
        return {**PUBLIC_HEADERS, **self._auth.signed_headers}

    async def change_subaccount_label(
        self,
        params: ChangeSubaccountLabelRequest,
    ) -> PrivateChangeSubaccountLabelResponse:
        """
        Updates the human-readable label for a subaccount. The label must be at most 16
        characters, otherwise an invalid-params error is returned. Requires a signed
        session key with account-info scope; on success it echoes back the subaccount ID
        and the new label.
        """

        url = self._endpoints.change_subaccount_label
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateChangeSubaccountLabelResponse)

        return result

    async def delete_subaccount(
        self,
        params: DeleteSubaccountRequest,
    ) -> DeleteSubaccountResponse:
        """
        Permanently deletes one of the caller's subaccounts via a signed action. The
        subaccount must be fully wound down: no balances or debt, no open orders, RFQs,
        or quotes, not a vault, not under auction, and not the wallet's fallback
        subaccount. Deletion never moves value; subaccount ids are never reused. This is
        an owner-or-admin operation (session keys need the admin scope).
        """

        url = self._endpoints.delete_subaccount
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, DeleteSubaccountResponse)

        return result

    async def get_all_portfolios(
        self,
        params: GetAllPortfoliosRequest,
    ) -> list[Subaccount]:
        """
        Returns the complete portfolio (same shape as get_subaccount) for every
        subaccount owned by the given wallet, including valuations, margin figures, open
        orders, positions, and collaterals. If an individual subaccount's portfolio
        cannot be built, it is returned as a placeholder entry with failed_to_fetch set
        to true rather than failing the whole request.
        """

        url = self._endpoints.get_all_portfolios
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, list[Subaccount])

        return result

    async def get_collaterals(
        self,
        params: GetCollateralsRequest,
    ) -> PrivateGetCollateralsResponse:
        """
        Returns the subaccount ID and the list of its collateral balances, including
        each asset's amount and current value valued against live feed data. A lighter
        alternative to get_subaccount when only collateral holdings are needed.
        """

        url = self._endpoints.get_collaterals
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateGetCollateralsResponse)

        return result

    async def get_margin(
        self,
        params: PrivateGetMarginRequest,
    ) -> GetMarginResponse:
        """
        Calculates net initial and maintenance margin for a subaccount before and after
        an optional simulated state change (position and/or collateral deltas), and
        whether that change would pass the margin requirement. Values are net margin —
        mark-to-market value minus the requirement — so positive means healthy. Does not
        take open-order margin into account. Margins use the subaccount's manager's
        params. Set is_delayed_liquidation to use its delayed-liquidation override
        instead, as order checks do; the request is rejected for a subaccount without
        one.
        """

        url = self._endpoints.get_margin
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetMarginResponse)

        return result

    async def get_positions(
        self,
        params: GetPositionsRequest,
    ) -> PrivateGetPositionsResponse:
        """
        Returns the subaccount ID and the list of its active positions, including size,
        mark price, average price, unrealized and realized PnL, and Greeks where
        applicable, valued against live feed data at request time. A lighter alternative
        to get_subaccount when only positions are needed.
        """

        url = self._endpoints.get_positions
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateGetPositionsResponse)

        return result

    async def get_subaccount(
        self,
        params: GetSubaccountRequest,
    ) -> Subaccount:
        """
        Returns the complete portfolio for a single subaccount: its label, manager and
        risk-universe identifiers, margin type and liquidation status, aggregate
        valuation and margin figures (positions, collaterals, initial and maintenance
        margin, open-order margin) as decimal strings, plus the full lists of open
        orders, positions, and collateral balances. Margin, mark price, and Greek values
        are computed from live feed data at request time.
        """

        url = self._endpoints.get_subaccount
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, Subaccount)

        return result

    async def get_subaccounts(
        self,
        params: GetSubaccountsRequest,
    ) -> PrivateGetSubaccountsResponse:
        """
        Returns the wallet address and the sorted list of subaccount IDs owned by that
        wallet. Yields an empty list if the wallet has no subaccounts.
        """

        url = self._endpoints.get_subaccounts
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateGetSubaccountsResponse)

        return result

    async def edit_session_key(
        self,
        params: EditSessionKeyRequest,
    ) -> SessionKey:
        """
        Updates an existing session key's label, IP allowlist, and/or off-chain scopes
        for a given wallet; it cannot change on-chain (protocol) scopes, for which you
        must re-register with private/set_session_key. Editing only the label needs
        account-info permission, while changing the IP allowlist or off-chain scopes
        requires admin/owner authorization. Returns the updated session key details.
        """

        url = self._endpoints.edit_session_key
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, SessionKey)

        return result

    async def session_keys(
        self,
        params: SessionKeysRequest,
    ) -> PrivateSessionKeysResponse:
        """
        Returns every session key registered to the given wallet, including expired and
        not-yet-activated keys, each with its public address, scopes, expiry, label, IP
        allowlist, and permitted subaccounts.
        """

        url = self._endpoints.session_keys
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateSessionKeysResponse)

        return result

    async def set_session_key(
        self,
        params: SetSessionKeyRequest,
    ) -> PrivateSetSessionKeyResponse:
        """
        Authorizes a new session key for a wallet from a signed action, granting it a
        set of on-chain (protocol) scopes and off-chain scopes with an expiry, an
        optional label, an optional IP allowlist, and an optional list of subaccounts it
        may act on (defaults to all of the wallet's subaccounts). Send the signed action
        fields (nonce, signer, signature, signature expiry, and module) alongside the
        requested scopes; the endpoint returns the registered key's public address and
        its granted scopes, expiry, allowlist, label, and subaccounts.
        """

        url = self._endpoints.set_session_key
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateSetSessionKeyResponse)

        return result

    async def set_session_key_debug(
        self,
        params: SetSessionKeyRequest,
    ) -> SetSessionKeyDebugResponse:
        """
        Takes the same params as private/set_session_key and rebuilds the session-key
        Action without executing anything, returning the EIP-712 encoded_data,
        encoded_data_hashed, action_hash, typed_data_hash, domain_separator,
        action_typehash, module, owner and expected_signer, plus the decoded session
        key, expiry, protocol scopes and subaccounts. Byte-compare these against your
        local computation to find why a signature is rejected. Requires a logged-in
        session.
        """

        url = self._endpoints.set_session_key_debug
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, SetSessionKeyDebugResponse)

        return result

    async def get_account(
        self,
        params: GetAccountRequest,
    ) -> PrivateGetAccountResponse:
        """
        Returns account-level information for a given wallet address: the list of its
        subaccount IDs, WebSocket rate limits (matching, non-matching, perp, and option
        messages per second) and any per-endpoint overrides, cancel-on-disconnect and
        RFQ-maker flags, the account creation timestamp, and a fee_info block with fee
        discounts and per-instrument maker/taker fee overrides expressed as decimals.
        Returns an account-not-found error if the wallet has never been registered.
        """

        url = self._endpoints.get_account
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateGetAccountResponse)

        return result

    async def batch_order(
        self,
        params: BatchOrderRequest,
    ) -> BatchOrderResponse:
        """
        Places, replaces and cancels orders for one subaccount in a single request.
        `orders` holds post-only limit orders and `cancels` holds open orders to cancel,
        each by order_id and instrument_name; together they hold 1 to 1000 items. Each
        order is a signed private/order payload; an order that also sets
        order_id_to_cancel or nonce_to_cancel replaces that open order, which must be on
        the same instrument. Every order must use the batch subaccount_id, the same
        signer, time_in_force post_only and order_type limit, with no trigger or algo
        fields, reduce_only or is_atomic_signing. The batch is checked as a whole first,
        including margin for all of its orders together; open orders that it cancels or
        replaces do not count. If a check fails, no order is placed or cancelled, and
        the error data names the failing order as `index=<n>` or the failing cancel as
        `cancel index=<n>`. A batch of cancels alone has no margin check. Otherwise, on
        each instrument the cancels apply before the orders. Returns one result per
        order with its nonce, order_id, status (open, rejected with its error, or
        pending if it had no result yet), final limit_price and cancelled_order_id, and
        one result per cancel with its order_id and status (cancelled, rejected with its
        error, or pending). A cancel of an order that is not open on the named
        instrument is rejected and does not affect the rest of the batch. A replace
        cancels its old order even when the new order is then rejected. A batch costs 50
        matching rate-limit points, whatever its size. A batch refused for lack of
        points costs nothing. Requires Orderbook trade scope for the instrument of every
        order; a batch of cancels alone requires any trade scope.
        """

        url = self._endpoints.batch_order
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, BatchOrderResponse)

        return result

    async def cancel(
        self,
        params: CancelOrderRequest,
    ) -> Order:
        """
        Cancels one resting order identified by order_id, subaccount_id and
        instrument_name. Requires any trade scope on the session; returns the cancelled
        order with its final status.
        """

        url = self._endpoints.cancel
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, Order)

        return result

    async def cancel_algo_order(
        self,
        params: CancelAlgoOrderRequest,
    ) -> Order:
        """
        Cancels a single active algo order identified by order_id and subaccount_id,
        stopping any further child-order execution. Requires any trade scope; returns
        the cancelled order.
        """

        url = self._endpoints.cancel_algo_order
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, Order)

        return result

    async def cancel_all(
        self,
        params: CancelAllRequest,
    ) -> str:
        """
        Cancels every open order on the given subaccount. Optional cancel_trigger_orders
        and cancel_algo_orders flags additionally clear the subaccount's trigger and
        algo orders in the same call. Requires any trade scope; returns "ok" on success.
        """

        url = self._endpoints.cancel_all
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, str)

        return result

    async def cancel_all_algo_orders(
        self,
        params: CancelAllAlgoOrdersRequest,
    ) -> str:
        """
        Cancels every active algo order on the given subaccount. Requires any trade
        scope; returns "ok" on success.
        """

        url = self._endpoints.cancel_all_algo_orders
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, str)

        return result

    async def cancel_all_trigger_orders(
        self,
        params: CancelAllTriggerOrdersRequest,
    ) -> str:
        """
        Cancels every pending trigger order on the given subaccount. Requires any trade
        scope; returns "ok" on success.
        """

        url = self._endpoints.cancel_all_trigger_orders
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, str)

        return result

    async def cancel_by_instrument(
        self,
        params: CancelByInstrumentRequest,
    ) -> CancelByInstrumentResponse:
        """
        Cancels every open order for a subaccount on a single instrument. Requires any
        trade scope; returns the number of orders cancelled.
        """

        url = self._endpoints.cancel_by_instrument
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, CancelByInstrumentResponse)

        return result

    async def cancel_by_label(
        self,
        params: CancelByLabelRequest,
    ) -> CancelByLabelResponse:
        """
        Cancels a subaccount's open orders that carry the given client label, optionally
        scoped to a single instrument_name. When an instrument is supplied the call is
        acknowledged with the number of orders cancelled; without one it runs as a bulk
        fire-and-forget cancel and returns a -1 sentinel count. Requires any trade
        scope.
        """

        url = self._endpoints.cancel_by_label
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, CancelByLabelResponse)

        return result

    async def cancel_by_nonce(
        self,
        params: CancelByNonceRequest,
    ) -> CancelByNonceResponse:
        """
        Cancels a single order identified by its signing nonce, instrument_name and
        subaccount_id. The owning wallet is taken from the authenticated session rather
        than the request. Requires any trade scope; returns the cancelled order.
        """

        url = self._endpoints.cancel_by_nonce
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, CancelByNonceResponse)

        return result

    async def cancel_trigger_order(
        self,
        params: CancelTriggerOrderRequest,
    ) -> Order:
        """
        Cancels a single pending trigger order identified by order_id and subaccount_id.
        Requires any trade scope; returns the cancelled order.
        """

        url = self._endpoints.cancel_trigger_order
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, Order)

        return result

    async def get_algo_orders(
        self,
        params: GetAlgoOrdersRequest,
    ) -> list[Order]:
        """
        Returns all active algo orders (e.g. time-sliced execution orders) for the given
        subaccount as a flat list. Read-only query.
        """

        url = self._endpoints.get_algo_orders
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, list[Order])

        return result

    async def get_open_orders(
        self,
        params: GetOpenOrdersRequest,
    ) -> AggregatedOrdersResult:
        """
        Returns all currently open orders for the given subaccount, including each
        order's instrument, direction, prices, amounts and status. Only orders resting
        on the order book are returned: pending trigger orders that have not yet fired
        are available from get_trigger_orders, and active algo orders from
        get_algo_orders. Once a trigger order fires, the resulting order appears here if
        it rests on the book rather than filling immediately; algo orders execute as IOC
        slices and so never rest here. Read-only query.
        """

        url = self._endpoints.get_open_orders
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, AggregatedOrdersResult)

        return result

    async def get_order(
        self,
        params: GetOrderRequest,
    ) -> Order:
        """
        Returns one order (active or completed) by order_id and subaccount_id; the
        subaccount filter enforces ownership. Returns the order or an order-does-not-
        exist error.
        """

        url = self._endpoints.get_order
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, Order)

        return result

    async def get_trigger_orders(
        self,
        params: GetTriggerOrdersRequest,
    ) -> AggregatedTriggerOrdersResult:
        """
        Returns all pending trigger (conditional) orders for the given subaccount that
        have not yet fired. Read-only query.
        """

        url = self._endpoints.get_trigger_orders
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, AggregatedTriggerOrdersResult)

        return result

    async def order(
        self,
        params: CreateOrderRequest,
    ) -> OrderCreatedResponse:
        """
        Submits a signed limit or market order for a subaccount, specifying instrument,
        direction, amount, limit price and max fee, plus optional flags like time-in-
        force, reduce-only, post-only and MMP. The same endpoint also creates trigger
        orders (via trigger_type/trigger_price) and algo orders (via algo_type), though
        the two cannot be combined in one request. Requires a signed order payload and
        Orderbook trade scope for the instrument's asset; returns the created order with
        its assigned id and current status.
        """

        url = self._endpoints.order
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, OrderCreatedResponse)

        return result

    async def order_debug(
        self,
        params: CreateOrderRequest,
    ) -> OrderDebugResponse:
        """
        Takes the same params as private/order and rebuilds the order Action without
        executing anything, returning the EIP-712 encoded_data, encoded_data_hashed,
        action_hash, typed_data_hash, domain_separator, action_typehash, module, owner
        and expected_signer, plus the decoded order action data. Byte-compare these
        against your local computation to find why a signature is rejected. Requires a
        logged-in session; no trade scope needed.
        """

        url = self._endpoints.order_debug
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, OrderDebugResponse)

        return result

    async def order_quote(
        self,
        params: OrderQuoteRequest,
    ) -> OrderQuoteResponse:
        """
        Dry-run pricing helper that estimates the outcome of a prospective order without
        placing it, returning projected fill price and amount, fees, pre/post initial
        margin, realized PnL, resulting order status and (where relevant) liquidation
        price and max tradable amount. All monetary values are returned as decimal
        strings. The private variant requires account-level authentication.
        """

        url = self._endpoints.order_quote
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, OrderQuoteResponse)

        return result

    async def replace(
        self,
        params: ReplaceOrderRequest,
    ) -> ReplaceOrderResponse:
        """
        Atomically cancels a resting order (identified by order_id_to_cancel or
        nonce_to_cancel) and submits a replacement order in a single request. The
        payload is a full new-order specification plus the cancel target and an optional
        expected_filled_amount guard. Requires a signed order payload and Orderbook
        trade scope; returns both the cancelled and the newly created order.
        """

        url = self._endpoints.replace
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, ReplaceOrderResponse)

        return result

    async def accept_block_proposal(
        self,
        params: AcceptBlockProposalRequest,
    ) -> BlockProposalResultPublic:
        """
        Accepts a block proposal and executes its block trade at once. The caller signs
        the taker side of private/execute_block_trade for its own subaccount, over the
        legs and prices of the proposal, in the opposite direction to the proposal's
        direction. Send proposal_id with the signed fields subaccount_id, nonce, signer,
        max_fee, signature_expiry_sec and signature. The params have no legs or
        direction: the exchange uses those of the proposal, so a side signed over other
        terms fails the signature check. The first valid accept wins. The block trade
        executes at the prices of the proposal, with no broker fee. Returns the proposal
        with status executed and its block_trade_id. A failed accept leaves the proposal
        open, unless the maker side can no longer execute. The proposal is then
        cancelled, and the accept fails with block_proposal_not_open (11118). The error
        of a failed accept has no details, so it shows nothing about the maker. The
        caller can check its own side with private/verify_block_trade. If the outcome of
        the block trade is not known, the proposal stays executing until it expires, and
        private/get_block_trades shows whether the block trade executed. Fails with
        block_proposal_not_found (11117) if no proposal has that id, or if the proposal
        has a recipient_wallet that is not the caller's wallet. Fails with
        block_proposal_not_open (11118) if the proposal is not open: it executed, was
        cancelled or declined, expired, or another accept is in progress. Fails with
        block_trade_same_owner (11115) if the caller's wallet made the proposal, and
        with block_trade_outside_price_band (11123) if the total cost is now outside the
        price band. Requires the block_trade off-chain scope. A session key that signs
        the side needs block_trade and an RFQ trade scope for every instrument in the
        legs.
        """

        url = self._endpoints.accept_block_proposal
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, BlockProposalResultPublic)

        return result

    async def cancel_batch_quotes(
        self,
        params: CancelBatchQuotesRequest,
    ) -> CancelBatchResult:
        """
        Cancels all open quotes on a subaccount that match the supplied filters (any
        combination of quote_id, rfq_id, label, and nonce, applied together) in a single
        atomic operation. Omitting the optional filters targets all of the subaccount's
        open quotes. Returns the list of cancelled quote ids. Requires an RFQ trade
        scope.
        """

        url = self._endpoints.cancel_batch_quotes
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, CancelBatchResult)

        return result

    async def cancel_batch_rfqs(
        self,
        params: CancelBatchRfqsRequest,
    ) -> CancelBatchRfqsResponse:
        """
        Cancels all open RFQs on a subaccount that match the supplied filters (any
        combination of rfq_id, label, and nonce, applied together), cascade-cancelling
        their quotes. Omitting the optional filters targets all of the subaccount's open
        RFQs. Returns the set of cancelled RFQs. Requires an RFQ trade scope.
        """

        url = self._endpoints.cancel_batch_rfqs
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, CancelBatchRfqsResponse)

        return result

    async def cancel_block_proposal(
        self,
        params: CancelBlockProposalRequest,
    ) -> BlockProposalPrivateResponse:
        """
        Ends an open block proposal and returns it. When the maker calls it, the status
        becomes cancelled. When the recipient_wallet of the proposal calls it, the
        status becomes declined. Only an open proposal can be cancelled or declined.
        After a successful call, the proposal can never execute. Fails with
        block_proposal_not_found (11117) if no proposal has that id, or if the caller is
        neither its maker nor its recipient. Fails with block_proposal_not_open (11118)
        if the proposal is not open, for example because it has executed or an accept is
        in progress. Requires the block_trade off-chain scope.
        """

        url = self._endpoints.cancel_block_proposal
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, BlockProposalPrivateResponse)

        return result

    async def cancel_quote(
        self,
        params: CancelQuoteRequest,
    ) -> Quote:
        """
        Cancels one open quote owned by the subaccount, identified by quote_id
        (optionally further constrained by rfq_id, label, or nonce). Returns the
        cancelled quote, or a quote-not-found error if it does not exist or is no longer
        open. Requires an RFQ trade scope.
        """

        url = self._endpoints.cancel_quote
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, Quote)

        return result

    async def cancel_rfq(
        self,
        params: CancelRfqRequest,
    ) -> str:
        """
        Cancels one open RFQ owned by the given subaccount and cascade-cancels any
        quotes makers have submitted against it, notifying those makers. Identify the
        RFQ by its rfq_id. Returns "ok" on success. Requires an RFQ trade scope.
        """

        url = self._endpoints.cancel_rfq
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, str)

        return result

    async def execute_block_trade(
        self,
        params: ExecuteBlockTradeRequest,
    ) -> BlockTradeExecuteResponse:
        """
        Settles a block trade: a multi-leg trade that two parties agree off the
        platform, directly or through a broker. Each party signs its own side. The maker
        side signs the same payload as an RFQ quote and the taker side signs the same
        payload as an RFQ execution, over the same priced legs. Anyone who holds both
        signed sides can submit them, and the submitter needs no access to either
        subaccount. A submitter can add a broker fee to each side with extra_fee and
        referral_code, up to that side's signed max_fee. The trade settles at the signed
        prices in one atomic step. The total cost must be inside the currency's RFQ
        price band for both sides, as within_price_band in private/simulate_block_trade
        and private/verify_block_trade reports. Each leg must be at least 100 times its
        instrument's minimum_amount. Returns the block_trade_id and the trades of each
        side. Fails with block_trade_outside_price_band (11123) if the total cost is
        outside the band, with block_trades_not_available_for_currency (11124) if the
        currency has no band, and with invalid_amount (11012) if a leg is too small.
        Requires the block_trade off-chain scope; RFQ scopes do not cover block trades.
        A session key that signs a side needs block_trade and an RFQ trade scope for
        every instrument in the legs, or fails with unauthorized_key_scope (14031).
        """

        url = self._endpoints.execute_block_trade
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, BlockTradeExecuteResponse)

        return result

    async def execute_quote(
        self,
        params: ExecuteQuoteRequest,
    ) -> QuoteExecuteResponse:
        """
        Taker-side call that accepts a specific maker quote and settles the trade
        atomically. You reference the rfq_id and quote_id and supply the taker's priced
        legs, direction, max fee, and EIP-712 signature (signer, signature, nonce,
        expiry), with an optional taker-protection flag. It does not check the RFQ's
        max_total_cost or min_total_cost. The signature is verified and the taker fill,
        maker quote, and RFQ are updated together in one atomic step. Requires trade
        scope for every instrument in the legs.
        """

        url = self._endpoints.execute_quote
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, QuoteExecuteResponse)

        return result

    async def get_block_proposals(
        self,
        params: GetBlockProposalsRequest,
    ) -> BlockProposalGetResponse:
        """
        Returns the block proposals that the wallet made or received as
        recipient_wallet: the open ones and those that ended recently, most recently
        updated first. Each proposal shows maker_wallet, recipient_wallet, the maker's
        direction and the priced legs. The taker trades the opposite direction. status
        is open, executing (an accept is in progress), executed (block_trade_id
        identifies the block trade), cancelled (by the maker), declined (by the
        recipient) or expired. A proposal can be accepted until expires_at_sec (UTC
        seconds). Requires the block_trade off-chain scope.
        """

        url = self._endpoints.get_block_proposals
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, BlockProposalGetResponse)

        return result

    async def get_block_trade(
        self,
        params: GetBlockTradeRequest,
    ) -> BlockTradeHistoryResponse:
        """
        Returns the caller's side of one block trade, by block_trade_id, for a wallet or
        one of its subaccounts: the block's time, the caller's liquidity role and the
        caller's trades, one per leg, in the private/get_trade_history shape with their
        batch status and tx_hash. Fails with a block-trade-not-found error if no trade
        of the wallet or subaccount has that id. A session key restricted to some
        subaccounts sees only their blocks.
        """

        url = self._endpoints.get_block_trade
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, BlockTradeHistoryResponse)

        return result

    async def get_block_trades(
        self,
        params: GetBlockTradesRequest,
    ) -> PaginatedBlockTradesResult:
        """
        Returns a paginated history of the caller's block trades for a wallet or one of
        its subaccounts, newest first. Pages count blocks, not trades. Each block has
        its time, the caller's liquidity role and the caller's trades, one per leg, in
        the private/get_trade_history shape. Optional filters: a time window, an
        instrument name and a direction. A block matches the instrument filter if it has
        a trade in that instrument, and the direction filter if any of the caller's
        trades has that direction. A matching block returns all of its trades. A session
        key restricted to some subaccounts sees only their blocks.
        """

        url = self._endpoints.get_block_trades
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PaginatedBlockTradesResult)

        return result

    async def get_maker_rfq_history(
        self,
        params: GetMakerRfqHistoryRequest,
    ) -> RFQPollResponse:
        """
        Maker-side history of RFQs the subaccount was eligible to quote, i.e. RFQs open
        to all makers or naming the maker's wallet as a counterparty, including ones the
        maker never quoted. Returns filled, cancelled and expired RFQs only; use
        private/poll_rfqs for open ones. Supports filtering by rfq_id, status, an
        originating RFQ subaccount, and an RFQ creation-time window, with pagination.
        Without from_timestamp, the window covers the 30 days before to_timestamp (or
        before now). Newest RFQs first. Returns the same public RFQ view as
        private/poll_rfqs, with fill rates unset. An RFQ appears here a few seconds
        after it leaves private/poll_rfqs.
        """

        url = self._endpoints.get_maker_rfq_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, RFQPollResponse)

        return result

    async def get_quotes(
        self,
        params: GetQuotesRequest,
    ) -> QuoteGetResponse:
        """
        Returns a paginated, merged view of a subaccount's quotes, combining currently
        open quotes with the archived history of filled, cancelled, and expired ones.
        Supports filtering by quote_id, rfq_id, status, and a from/to timestamp window,
        with page and page_size controls. Each entry includes priced legs, direction,
        fees, liquidity role, and fill percentage.
        """

        url = self._endpoints.get_quotes
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, QuoteGetResponse)

        return result

    async def get_rfqs(
        self,
        params: GetRfqsRequest,
    ) -> RFQGetResponse:
        """
        Returns a paginated, merged view of a subaccount's RFQs, combining currently
        open RFQs with the archived history of filled, cancelled, and expired ones.
        Supports filtering by rfq_id, status, and a from/to timestamp window, with page
        and page_size controls. Each entry includes legs, status, timestamps, cost
        bounds, and fill percentage.
        """

        url = self._endpoints.get_rfqs
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, RFQGetResponse)

        return result

    async def invalidate_block_trade_signature(
        self,
        params: InvalidateBlockTradeSignatureRequest,
    ) -> str:
        """
        Invalidates a signed block-trade side of the given subaccount, identified by its
        nonce, so that private/execute_block_trade rejects it. The nonce can be at most
        one hour ahead of the server clock. Fails with a non-unique-nonce error if the
        side has already executed or its execution is in progress. Returns "ok" on
        success. Requires the block_trade off-chain scope.
        """

        url = self._endpoints.invalidate_block_trade_signature
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, str)

        return result

    async def poll_quotes(
        self,
        params: PollQuotesRequest,
    ) -> QuotePollResponse:
        """
        Taker-side call that lists the maker quotes received against RFQs owned by the
        subaccount. Supports filtering by quote_id, rfq_id, status, and a timestamp
        window, with pagination. Returns public quote views (including the maker's
        wallet) without any signing material.
        """

        url = self._endpoints.poll_quotes
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, QuotePollResponse)

        return result

    async def poll_rfqs(
        self,
        params: PollRfqsRequest,
    ) -> RFQPollResponse:
        """
        Maker-side call that lists the RFQs a subaccount is eligible to quote, i.e. RFQs
        that are open to all makers or that name the maker's wallet as a counterparty.
        Supports filtering by rfq_id, status, an originating RFQ subaccount, and a
        timestamp window, with pagination. Returns public RFQ views without taker-
        private signing material.
        """

        url = self._endpoints.poll_rfqs
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, RFQPollResponse)

        return result

    async def replace_quote(
        self,
        params: ReplaceQuoteRequest,
    ) -> QuoteReplaceResponse:
        """
        Maker-side call that atomically cancels an existing quote and submits a new
        signed quote for the same RFQ in one operation. You provide the new priced legs,
        direction, max fee, and EIP-712 signature, plus the quote to cancel (by quote_id
        or nonce_to_cancel). Returns the cancellation result together with the newly
        created quote. Requires trade scope for every instrument quoted.
        """

        url = self._endpoints.replace_quote
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, QuoteReplaceResponse)

        return result

    async def rfq_get_best_quote(
        self,
        params: RfqGetBestQuoteRequest,
    ) -> RfqGetBestQuoteResponse:
        """
        Taker-side dry run that evaluates a prospective RFQ (its legs and intended
        direction) without creating anything. Returns the best available maker quote if
        one exists. It returns no quote when the best quote breaks the RFQ's
        max_total_cost or min_total_cost. The response also includes the expected fee,
        validity, projected liquidation prices, and realized-PnL estimate for taking it.
        """

        url = self._endpoints.rfq_get_best_quote
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, RfqGetBestQuoteResponse)

        return result

    async def send_block_proposal(
        self,
        params: SendBlockProposalRequest,
    ) -> BlockProposalPrivateResponse:
        """
        Posts the caller's signed maker side of a block trade as a block proposal, for a
        taker to accept with private/accept_block_proposal. The side is signed as the
        maker side of private/execute_block_trade. The exchange keeps the signature, and
        no other user can see it. With recipient_wallet, only that wallet can see and
        accept the proposal. With listed true, the proposal is on the public list that
        public/get_block_proposals returns, and anyone can accept it. With neither,
        anyone who has the proposal_id can read and accept the proposal, so share the id
        only with the intended counterparty. A listed proposal cannot have a
        recipient_wallet. The proposal can be accepted while the signed side can
        execute: until 60 seconds before its signature_expiry_sec, or 59 minutes after
        its nonce time, whichever is first. The response gives that time as
        expires_at_sec. So the signed signature_expiry_sec sets how long the proposal
        stays open. A proposal must stay open for at least 60 seconds, or the call fails
        with invalid_params (-32602). The side must pass the checks that
        private/verify_block_trade makes for a maker side, except that its nonce time
        can be up to 59 minutes old. Its total cost must be inside the currency's RFQ
        price band. A proposal trades with no broker fee. A wallet can have a limited
        number of open proposals. Returns the proposal with its proposal_id. Its maker
        and its recipient also receive it on the `{wallet}.block_proposals` channel.
        Fails with block_trade_outside_price_band (11123) if the total cost is outside
        the band, with block_trades_not_available_for_currency (11124) if the currency
        has no band, with insufficient_funds (11000) if the side does not have enough
        margin, with block_trade_same_owner (11115) if recipient_wallet is the caller's
        wallet, with non_unique_nonce (11017) if an open proposal already uses the
        nonce, and with rate_limit_exceeded (-32000) if the wallet has too many open
        proposals. Requires the block_trade off-chain scope. A session key that signs
        the side needs block_trade and an RFQ trade scope for every instrument in the
        legs.
        """

        url = self._endpoints.send_block_proposal
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, BlockProposalPrivateResponse)

        return result

    async def send_quote(
        self,
        params: SendQuoteRequest,
    ) -> Quote:
        """
        Maker-side call that submits a priced, signed quote in response to an existing
        RFQ. You provide the priced legs, direction, max fee, an EIP-712 signature
        (signer, signature, nonce, expiry), and optional label or MMP flag. The quote's
        signature is verified and validated against the referenced RFQ before it is
        stored. Returns the created quote. Requires trade scope for every instrument
        quoted.
        """

        url = self._endpoints.send_quote
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, Quote)

        return result

    async def send_rfq(
        self,
        params: SendRfqRequest,
    ) -> Rfq:
        """
        Taker-side call that opens a new RFQ for a multi-leg structure on a subaccount,
        inviting makers to quote it. You supply the legs (instrument, amount, and
        direction per leg) plus optional min/max total cost limits that filter only the
        best quote, a partial-fill step, a label, and a list of specific counterparties
        to restrict who can see it. Returns the created RFQ including its assigned id
        and validity window. Requires trade scope for every instrument in the legs.
        """

        url = self._endpoints.send_rfq
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, Rfq)

        return result

    async def simulate_block_trade(
        self,
        params: SimulateBlockTradeRequest,
    ) -> BlockTradeSideCheckResponse:
        """
        Estimates one side of a block trade for the caller's subaccount before it is
        signed. Takes the side's direction, the agreed priced legs and an optional
        extra_fee. Returns the total fee the side would pay, extra_fee included, its
        initial margin before and after the trade, and within_price_band, which is
        whether the total cost is inside the currency's RFQ price band for both sides,
        or null if the currency has no band. Also returns price_band_min_total_cost and
        price_band_max_total_cost, the lowest and highest total cost at which this side
        is inside the band. Fails with invalid_amount (11012) if a leg is smaller than
        100 times its instrument's minimum_amount. A side without enough margin returns
        is_valid false and the reason, not an error. Requires the block_trade off-chain
        scope.
        """

        url = self._endpoints.simulate_block_trade
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, BlockTradeSideCheckResponse)

        return result

    async def verify_block_trade(
        self,
        params: VerifyBlockTradeRequest,
    ) -> BlockTradeSideCheckResponse:
        """
        Checks one signed side of a block trade for the caller's subaccount, as
        private/execute_block_trade would check it now: its signature, nonce and
        signature lifetime. Takes the signed side in the private/execute_block_trade
        shape and its role, maker or taker. Returns the total fee the side would pay,
        its initial margin before and after the trade, expires_at_sec, the last second
        at which the side can execute, and within_price_band, which is whether the total
        cost is inside the currency's RFQ price band for both sides, or null if the
        currency has no band. Also returns price_band_min_total_cost and
        price_band_max_total_cost, the lowest and highest total cost at which this side
        is inside the band. Fails with invalid_amount (11012) if a leg is smaller than
        100 times its instrument's minimum_amount. A side without enough margin returns
        is_valid false and the reason, not an error. The side stays usable. Requires the
        block_trade off-chain scope.
        """

        url = self._endpoints.verify_block_trade
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, BlockTradeSideCheckResponse)

        return result

    async def liquidate(
        self,
        params: PrivateLiquidateRequest,
    ) -> PrivateLiquidateResponse:
        """
        Bids on an open liquidation auction. Names the bidder's own subaccount, the
        account being auctioned, the fraction of it to absorb as a whole percent (a
        multiple of 0.01), and a signed limit price. The limit is compared against the
        discounted price of the whole remaining account — the quote's
        estimated_bid_price — not against the cash the bid actually moves, and it is
        negative for an insolvent auction where the security module pays the bidder. The
        realized fill is capped at the auction's current maximum proportion, so it can
        land below the requested percent. Quote the auction first with
        public/get_live_auctions or the auctions.watch channel: both the price and the
        fraction on offer move with wall-clock and with the account's mark.
        """

        url = self._endpoints.liquidate
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateLiquidateResponse)

        return result

    async def cancel_all_vault_requests(
        self,
        params: CancelVaultRequestRequest,
    ) -> VaultCancelResponse:
        """
        Submits a signed cancel action that drains all of the caller's pending deposit
        and withdraw requests for a given vault and posts the corresponding on-chain
        operation. Input is the vault subaccount; any subaccount the caller owns may
        sign. Requires the user-cancel permission.
        """

        url = self._endpoints.cancel_all_vault_requests
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultCancelResponse)

        return result

    async def get_live_vault_requests(
        self,
        params: GetLiveVaultRequestsRequest,
    ) -> MultipleVaultRequestsResponse:
        """
        Returns the caller's currently-pending vault deposit and withdraw requests, read
        live from the vault queue. Not paginated (the live queue is bounded); settled
        and terminal history is served by get_vault_request_history. The wallet
        parameter must match the authenticated connection.
        """

        url = self._endpoints.get_live_vault_requests
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, MultipleVaultRequestsResponse)

        return result

    async def get_shareholder_vaults(
        self,
        params: GetShareholderVaultsRequest,
    ) -> VaultIdsResponse:
        """
        Returns the subaccount ids of the vaults in which the given wallet holds shares.
        The wallet parameter must match the authenticated connection. Read-only.
        """

        url = self._endpoints.get_shareholder_vaults
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultIdsResponse)

        return result

    async def get_vault_request_history(
        self,
        params: GetVaultRequestHistoryRequest,
    ) -> PaginatedVaultRequestHistory:
        """
        Returns the caller's full vault action history (deposits, withdrawals, force-
        withdrawals, and cancels) across every status — enqueued, requested, applied,
        cancelled, rejected, or expired — with one row per action at its latest state.
        Paginated by page and page_size; monetary amounts, prices, and share counts are
        decimal strings. The wallet parameter must match the authenticated connection.
        """

        url = self._endpoints.get_vault_request_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PaginatedVaultRequestHistory)

        return result

    async def get_vault_shares(
        self,
        params: GetVaultSharesRequest,
    ) -> VaultSharesResponse:
        """
        Returns the caller's share balance for every vault it holds shares in, each
        paired with the full enriched vault row (the same shape as public/get_vault).
        The wallet parameter must match the authenticated connection. Read-only.
        """

        url = self._endpoints.get_vault_shares
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultSharesResponse)

        return result

    async def request_vault_deposit(
        self,
        params: RequestVaultDepositRequest,
    ) -> VaultRequestAckResponse:
        """
        Submits a signed deposit action from the user's source subaccount and enqueues
        it in the vault's pending-deposit queue for the curator to settle. Inputs are
        the target vault subaccount, the deposit asset, and the amount as a decimal
        string. Returns an acknowledgement with the queued request; requires the user-
        deposit permission.
        """

        url = self._endpoints.request_vault_deposit
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultRequestAckResponse)

        return result

    async def request_vault_withdraw(
        self,
        params: RequestVaultWithdrawRequest,
    ) -> VaultRequestAckResponse:
        """
        Submits a signed withdraw action that enqueues a request to burn a given number
        of vault shares and redeem the proceeds to the user's subaccount. Inputs are the
        vault subaccount and the share quantity to burn (decimal string). Returns an
        acknowledgement with the queued request; requires the user-withdraw permission.
        """

        url = self._endpoints.request_vault_withdraw
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultRequestAckResponse)

        return result

    async def burn_vault_shares(
        self,
        params: BurnSharesRequest,
    ) -> VaultSettleResponse:
        """
        Curator-only endpoint that settles a pending withdraw request by signing a burn
        approval at a quoted share price (USD per share). Takes the request id and the
        user's withdraw-action hash, burns the shares, and returns the settlement
        result. Requires the curator mint-and-burn permission.
        """

        url = self._endpoints.burn_vault_shares
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultSettleResponse)

        return result

    async def create_vault(
        self,
        params: CreateVaultRequest,
    ) -> VaultCreateResponse:
        """
        Registers a new vault on-chain from a signed action; the signing wallet becomes
        the vault's curator and seeds the initial deposit from its funding subaccount.
        Inputs set the deposit asset, initial deposit amount, initial share price,
        management/performance fee rates (in basis points), max slippage, redemption
        cooldown, an optional benchmark asset for the high-water mark, and the max
        sequencer fee authorized. Requires the vault curator-create permission.
        """

        url = self._endpoints.create_vault
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultCreateResponse)

        return result

    async def force_burn(
        self,
        params: ForceBurnRequest,
    ) -> VaultForceBurnResponse:
        """
        Curator-signed endpoint that builds an on-chain action to forcibly redeem a
        given holder's entire share balance at the current mark-to-market share price.
        Inputs are the vault subaccount the curator signs on, the EIP-712 envelope
        (nonce, signer, signature, expiry), and the holder's wallet address. Requires
        the curator mint-and-burn permission; the protocol re-verifies the curator
        signature.
        """

        url = self._endpoints.force_burn
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultForceBurnResponse)

        return result

    async def get_curated_vaults(
        self,
        params: GetCuratedVaultsRequest,
    ) -> VaultIdsResponse:
        """
        Returns the subaccount ids of the vaults curated by the given wallet. The wallet
        parameter must match the authenticated connection. Read-only.
        """

        url = self._endpoints.get_curated_vaults
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultIdsResponse)

        return result

    async def get_live_burn_requests(
        self,
        params: GetLiveBurnRequestsRequest,
    ) -> MultipleVaultRequestsResponse:
        """
        Curator-only endpoint that returns a FIFO page of a vault's pending withdraw
        (burn) requests. Inputs are the vault subaccount and a page limit. Requires the
        curator mint-and-burn permission.
        """

        url = self._endpoints.get_live_burn_requests
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, MultipleVaultRequestsResponse)

        return result

    async def get_live_mint_requests(
        self,
        params: GetLiveMintRequestsRequest,
    ) -> MultipleVaultRequestsResponse:
        """
        Curator-only endpoint that returns a FIFO page of a vault's pending deposit
        (mint) requests. Inputs are the vault subaccount and a page limit. Requires the
        curator mint-and-burn permission.
        """

        url = self._endpoints.get_live_mint_requests
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, MultipleVaultRequestsResponse)

        return result

    async def mint_vault_shares(
        self,
        params: MintSharesRequest,
    ) -> VaultSettleResponse:
        """
        Curator-only endpoint that settles a pending deposit request by signing a mint
        approval at a quoted share price (USD per share). Takes the request id and the
        user's deposit-action hash, mints the corresponding shares, and returns the
        settlement result. Requires the curator mint-and-burn permission.
        """

        url = self._endpoints.mint_vault_shares
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultSettleResponse)

        return result

    async def reject_deposit_request(
        self,
        params: RejectDepositRequestRequest,
    ) -> VaultRequestAckResponse:
        """
        Curator-only endpoint that removes a queued deposit request off-chain (no on-
        chain settlement), recording the rejection with an optional short reason. Takes
        the request id and returns an acknowledgement. Requires the curator mint-and-
        burn permission.
        """

        url = self._endpoints.reject_deposit_request
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, VaultRequestAckResponse)

        return result

    async def update_vault_info(
        self,
        params: UpdateVaultInfoRequest,
    ) -> OffchainAckResponse:
        """
        Applies an off-chain patch to a vault the caller curates, updating any of its
        display name, description, advisory mark-to-market cap (a USD decimal), or
        whitelist-only flag. Only the fields supplied are changed. The caller must own
        the vault's subaccount (i.e. be its curator); description length is capped.
        """

        url = self._endpoints.update_vault_info
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, OffchainAckResponse)

        return result

    async def get_deposit_history(
        self,
        params: GetDepositHistoryRequest,
    ) -> DepositHistoryResult:
        """
        Returns settled deposits for a single subaccount or an entire wallet (specify
        exactly one), optionally bounded by a start/end timestamp window. Each entry
        reports the deposited amount as a decimal, the fee routed to the security module
        (the net credited amount is amount minus fee), and the resolved settlement batch
        and status. A deposit that could not reach its target is credited to the
        wallet's fallback subaccount instead: it reports `is_fallback: true` and the
        rejection that caused it in `fallback_error_code`, `fallback_error_message` and
        `fallback_error_data`.
        """

        url = self._endpoints.get_deposit_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, DepositHistoryResult)

        return result

    async def get_erc20_transfer_history(
        self,
        params: GetErc20TransferHistoryRequest,
    ) -> TransferHistoryResult:
        """
        Returns settled spot (ERC-20) transfers involving a single subaccount or an
        entire wallet (specify exactly one), optionally bounded by a start/end timestamp
        window. Each entry reports the transfer amount and fee as decimals along with
        direction — the sender sees the gross amount plus fee, the receiver sees the net
        credit — plus the resolved settlement batch and status.
        """

        url = self._endpoints.get_erc20_transfer_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, TransferHistoryResult)

        return result

    async def get_funding_history(
        self,
        params: GetFundingHistoryRequest,
    ) -> PerpSettlementHistoryResponse:
        """
        Returns a paginated history of perpetual funding (settlement) events for a
        single subaccount or an entire wallet (specify exactly one), optionally bounded
        by a start/end timestamp window and filtered by perpetual instrument name. The
        response includes the funding events with their instrument name and settled
        amounts, plus pagination info with total count and page count.
        """

        url = self._endpoints.get_funding_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PerpSettlementHistoryResponse)

        return result

    async def get_interest_history(
        self,
        params: GetInterestHistoryRequest,
    ) -> InterestHistoryResult:
        """
        Returns realized interest settlements per subaccount, for a single subaccount or
        an entire wallet (specify exactly one), optionally bounded by a start/end
        timestamp window. Each entry gives the asset the interest settled on and the
        settled interest as a decimal, where a negative value was paid (borrowed) and a
        positive value was received (supplied).
        """

        url = self._endpoints.get_interest_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, InterestHistoryResult)

        return result

    async def get_option_settlement_history(
        self,
        params: GetOptionSettlementHistoryParams,
    ) -> OptionSettlementHistoryResponse:
        """
        Returns option settlement (expiry) events for a single subaccount or an entire
        wallet (specify exactly one). Each settlement includes the reconstructed option
        instrument name, the settled amount and value for that expired position, and the
        realized settlement PnL against the position's cost basis, with and without
        trading fees.
        """

        url = self._endpoints.get_option_settlement_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, OptionSettlementHistoryResponse)

        return result

    async def get_order_history(
        self,
        params: GetOrderHistoryRequest,
    ) -> PaginatedOrdersResult:
        """
        Returns a paginated history of orders for a single subaccount or for an entire
        wallet (specify exactly one), optionally bounded by a from/to timestamp window.
        Only orders in a terminal state (filled, cancelled, expired) are recorded here,
        one record per order. Trigger and algo orders appear once they terminate,
        carrying their accumulated filled amount; while they are still live — including
        partially executed algo orders and trigger orders that have not yet fired — read
        them from get_trigger_orders and get_algo_orders instead. Each page includes the
        order records plus pagination info with the total count and number of pages.
        """

        url = self._endpoints.get_order_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PaginatedOrdersResult)

        return result

    async def get_trade_history(
        self,
        params: GetTradeHistoryRequest,
    ) -> PaginatedTradesResult:
        """
        Returns a paginated history of executed trades for a single subaccount or an
        entire wallet (specify exactly one), with optional filters for a time window,
        order id, instrument name, or quote id. The response includes the trade records
        and pagination info with total count and page count.
        """

        url = self._endpoints.get_trade_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PaginatedTradesResult)

        return result

    async def get_withdrawal_history(
        self,
        params: GetWithdrawalHistoryRequest,
    ) -> WithdrawalHistoryResult:
        """
        Returns settled withdrawals for a single subaccount or an entire wallet (specify
        exactly one), optionally bounded by a start/end timestamp window. Each entry
        reports the withdrawn amount as a decimal, the fee routed to the security module
        (the net amount sent to the recipient is amount minus fee), and the resolved
        settlement batch and status.
        """

        url = self._endpoints.get_withdrawal_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, WithdrawalHistoryResult)

        return result

    async def get_mmp_config(
        self,
        params: MmpScopeRequest,
    ) -> list[MmpConfigResult]:
        """
        Returns the market maker protection (MMP) settings for a subaccount, optionally
        filtered to a single currency. Each entry reports the amount and delta limits
        (as decimal strings), the rolling interval and freeze duration (in
        milliseconds), and the current freeze state, including whether MMP is currently
        frozen and the timestamp at which it unfreezes.
        """

        url = self._endpoints.get_mmp_config
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, list[MmpConfigResult])

        return result

    async def reset_mmp(
        self,
        params: MmpScopeRequest,
    ) -> str:
        """
        Clears an active market maker protection freeze and resets the rolling MMP
        window for a subaccount, optionally scoped to a single currency. Use this to
        resume quoting after MMP has frozen a subaccount. Requires a trading-scoped
        session key and returns "ok" on success.
        """

        url = self._endpoints.reset_mmp
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, str)

        return result

    async def set_mmp_config(
        self,
        params: SetMmpConfigRequest,
    ) -> SetMmpConfigResponse:
        """
        Creates or fully replaces the market maker protection settings for a subaccount
        and currency. Accepts an amount limit and delta limit (as decimals) plus the
        rolling interval and freeze duration in milliseconds; omitted limits default to
        zero. Requires a trading-scoped session key and echoes the applied configuration
        back.
        """

        url = self._endpoints.set_mmp_config
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, SetMmpConfigResponse)

        return result

    async def transfer_positions(
        self,
        params: TransferPositionsRequest,
    ) -> TransferPositionsResponse:
        """
        Atomically transfers one or more derivative positions between a maker and a
        taker subaccount using matched, signed transfer quotes. Each side supplies its
        subaccount, signer, nonce, signature, expiry, max fee, direction, and priced
        legs (instrument, amount, price); the two quotes must mirror each other.
        Requires a session key with transfer permission and returns the resulting
        operation details.
        """

        url = self._endpoints.transfer_positions
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, TransferPositionsResponse)

        return result

    async def transfer_positions_debug(
        self,
        params: TransferPositionsRequest,
    ) -> TransferPositionsDebugResponse:
        """
        Takes the same params as private/transfer_positions and rebuilds both the maker
        and taker Actions without executing anything, returning for each side the
        EIP-712 encoded_data, encoded_data_hashed, action_hash, typed_data_hash,
        domain_separator, action_typehash, module, owner and expected_signer, plus the
        decoded action data (the maker's priced legs, and the taker's order_hash
        committing to them). Byte-compare these against your local computation to find
        why a signature is rejected. Requires a logged-in session; no transfer scope
        needed.
        """

        url = self._endpoints.transfer_positions_debug
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, TransferPositionsDebugResponse)

        return result

    async def transfer_spot(
        self,
        params: PrivateTransferSpotRequest,
    ) -> PrivateTransferSpotResponse:
        """
        Submits a signed transfer of a single spot asset from one subaccount to another
        subaccount you own. You specify the source and destination subaccounts (or set
        new_subaccount_manager to create a new destination subaccount under a manager),
        the asset and its sub_id, the amount, a nonce, signer, signature with expiry,
        and the maximum USD sequencer fee. Requires a session key with a transfer
        permission and returns the operation id and uuid.
        """

        url = self._endpoints.transfer_spot
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateTransferSpotResponse)

        return result

    async def transfer_spot_debug(
        self,
        params: PrivateTransferSpotRequest,
    ) -> TransferSpotDebugResponse:
        """
        Takes the same params as private/transfer_spot and rebuilds the transfer Action
        without executing anything, returning the EIP-712 encoded_data,
        encoded_data_hashed, action_hash, typed_data_hash, domain_separator,
        action_typehash, module, owner and expected_signer, plus the decoded transfer
        action data. Byte-compare these against your local computation to find why a
        signature is rejected. Requires a logged-in session; no transfer scope needed.
        """

        url = self._endpoints.transfer_spot_debug
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, TransferSpotDebugResponse)

        return result

    async def transfer_spot_external(
        self,
        params: PrivateTransferSpotExternalRequest,
    ) -> PrivateTransferSpotExternalResponse:
        """
        Submits a signed transfer of a single spot asset to a subaccount belonging to a
        different owner. Alongside the standard transfer fields (asset, sub_id, amount,
        nonce, signer, signature, expiry, max USD fee) you give the recipient's wallet
        address and either an existing destination subaccount or 0 to create a new one
        under new_subaccount_manager; the max fee must cover both the transfer and any
        subaccount-creation cost. Requires a session key permitted to transfer to a
        different owner and returns the operation id and uuid.
        """

        url = self._endpoints.transfer_spot_external
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateTransferSpotExternalResponse)

        return result

    async def transfer_spot_external_debug(
        self,
        params: PrivateTransferSpotExternalRequest,
    ) -> TransferSpotExternalDebugResponse:
        """
        Takes the same params as private/transfer_spot_external and rebuilds the
        external transfer Action without executing anything, returning the EIP-712
        encoded_data, encoded_data_hashed, action_hash, typed_data_hash,
        domain_separator, action_typehash, module, owner and expected_signer, plus the
        decoded transfer action data including the recipient address. Byte-compare these
        against your local computation to find why a signature is rejected. Requires a
        logged-in session; no transfer scope needed.
        """

        url = self._endpoints.transfer_spot_external_debug
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, TransferSpotExternalDebugResponse)

        return result

    async def update_whitelisted_recipients(
        self,
        params: UpdateWhitelistedRecipientsRequest,
    ) -> UpdateWhitelistedRecipientsResponse:
        """
        Adds and/or removes recipient wallet addresses on an account's transfer
        whitelist via a signed, wallet-level action. Provide the owner wallet, signer,
        nonce, signature with expiry, and the add and remove address lists. This is an
        owner-or-admin operation (session keys need the admin scope); it returns the
        operation id, uuid, and the full whitelist after the update is applied.
        """

        url = self._endpoints.update_whitelisted_recipients
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, UpdateWhitelistedRecipientsResponse)

        return result

    async def update_whitelisted_recipients_debug(
        self,
        params: UpdateWhitelistedRecipientsRequest,
    ) -> UpdateWhitelistedRecipientsDebugResponse:
        """
        Takes the same params as private/update_whitelisted_recipients and rebuilds the
        whitelist Action without executing anything, returning the EIP-712 encoded_data,
        encoded_data_hashed, action_hash, typed_data_hash, domain_separator,
        action_typehash, module, owner and expected_signer, plus the decoded add and
        remove address lists. Byte-compare these against your local computation to find
        why a signature is rejected. Requires a logged-in session.
        """

        url = self._endpoints.update_whitelisted_recipients_debug
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, UpdateWhitelistedRecipientsDebugResponse)

        return result

    async def withdraw(
        self,
        params: PrivateWithdrawRequest,
    ) -> PrivateWithdrawResponse:
        """
        Submits a signed request to withdraw a spot asset out of a subaccount. You
        provide the subaccount id, asset name, amount in underlying units, a nonce, the
        signer, an EIP-712 signature with its expiry, and the maximum sequencer fee (in
        USD) you authorise; setting force_batch controls whether the withdrawal is
        batched. Requires a session key with withdraw permission, and returns the
        accepted operation id and its uuid for tracking.
        """

        url = self._endpoints.withdraw
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PrivateWithdrawResponse)

        return result

    async def get_withdraw_addresses(
        self,
        params: GetWithdrawAddressesParams,
    ) -> GetWithdrawAddressesResult:
        """
        Lists the account's withdraw addresses from private/register_withdraw_address:
        its EVM ones (their recipient is the wallet) and every withdraw address on its
        whitelisted_recipients. Each entry gives the destination chain id, the address
        kind (evm or solana), the recipient as registered and whether it is whitelisted,
        which session keys need before they can withdraw to it. A Solana address that
        was registered but never whitelisted is not listed.
        """

        url = self._endpoints.get_withdraw_addresses
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, GetWithdrawAddressesResult)

        return result

    async def register_bridge_deposit(
        self,
        params: RegisterBridgeDepositParams,
    ) -> PendingDepositBridgeOrigin:
        """
        Reports a bridge into one of the caller's deposit addresses the moment its
        source transaction is sent, so public/get_pending_deposits shows it as
        `bridging` at once with the expected amount, before the bridge's own API reports
        it. Rails: `lifi`, `layerzero` and `ccip`. Takes the rail, the source chain and
        transaction, the rail's transfer id (Li.Fi: the quote's transactionId, optional;
        LayerZero: the message guid; CCIP: the messageId), the deposit address, the
        source and delivered tokens and the expected amount. Idempotent per bridge.
        Display only: nothing is credited from it, and a registration its rail never
        confirms expires.
        """

        url = self._endpoints.register_bridge_deposit
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, PendingDepositBridgeOrigin)

        return result

    async def register_withdraw_address(
        self,
        params: RegisterWithdrawAddressParams,
    ) -> RegisterWithdrawAddressResult:
        """
        Returns the Ethereum withdraw address that forwards a withdrawal of a forwarded
        token to a recipient on its home chain, and records it so the forwarder watches
        it. Takes the wallet, the destination chain id (a key of the route file's
        withdraw_forwarding section; Solana is 101, devnet 103) and the recipient. On an
        EVM chain the recipient must be the account wallet; on Solana it must be a
        base58 wallet address, which is screened. Repeated calls return the same
        address; new registrations are rate limited per rolling window. Withdraw to the
        returned address with private/withdraw. Session keys without unbounded Admin
        scope must first add it with private/update_whitelisted_recipients.
        """

        url = self._endpoints.register_withdraw_address
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, RegisterWithdrawAddressResult)

        return result

    async def get_subaccount_value_history(
        self,
        params: GetSubaccountValueHistoryRequest,
    ) -> SubaccountValueHistoryResult:
        """
        private/get_subaccount_value_history
        """

        url = self._endpoints.get_subaccount_value_history
        data = encode_request(params)
        message = await self._session._send_request(url, data, headers=self.headers)
        envelope = decode_envelope(message)
        result = decode_result(envelope, SubaccountValueHistoryResult)

        return result


# ============================================================================
# Combined API Classes
# ============================================================================


class AsyncPublicAPI:
    """Combined Async public API"""

    def __init__(self, session: AsyncHTTPSession, config: ChainConfig):
        self.rpc = AsyncPublicRPC(session, config)


class AsyncPrivateAPI:
    """Combined Async private API"""

    def __init__(self, session: AsyncHTTPSession, config: ChainConfig, auth: AuthContext):
        self.rpc = AsyncPrivateRPC(session, config, auth)
