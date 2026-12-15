# ruff: noqa: E741,E501
from __future__ import annotations

from decimal import Decimal
from enum import StrEnum
from typing import Any, TypeAlias

from msgspec import UNSET, Struct, UnsetType, field


class AccountFeeInfo(Struct):
    base_fee_discount: str
    rfq_maker_discount: str
    rfq_taker_discount: str
    option_maker_fee: str | None | UnsetType = UNSET
    option_taker_fee: str | None | UnsetType = UNSET
    perp_maker_fee: str | None | UnsetType = UNSET
    perp_taker_fee: str | None | UnsetType = UNSET
    spot_maker_fee: str | None | UnsetType = UNSET
    spot_taker_fee: str | None | UnsetType = UNSET


Address: TypeAlias = str


class AddressKind(StrEnum):
    evm = 'evm'
    solana = 'solana'


class AlgoType(StrEnum):
    twap = 'twap'


class AssetType(StrEnum):
    option = 'option'
    perp = 'perp'
    erc20 = 'erc20'


class AuctionBidEvent(Struct):
    amounts_liquidated: dict[str, str]
    bidder_id: int
    cash_received: str
    discount_pnl: str
    operation_id: str
    percent_liquidated: str
    positions_realized_pnl: dict[str, str]
    positions_realized_pnl_excl_fees: dict[str, str]
    realized_pnl: str
    realized_pnl_excl_fees: str
    risk_universe_id: int
    timestamp: int
    tx_hash: str
    unit_price: str


class AuctionType(StrEnum):
    solvent = 'solvent'
    insolvent = 'insolvent'


class BatchCancelRequest(Struct):
    instrument_name: str
    order_id: str


class BatchCancelStatus(StrEnum):
    cancelled = 'cancelled'
    rejected = 'rejected'
    pending = 'pending'


class BatchOrderStatus(StrEnum):
    open = 'open'
    rejected = 'rejected'
    pending = 'pending'


class BatchStatus(StrEnum):
    Batching = 'Batching'
    Executing = 'Executing'
    Da = 'Da'
    Proving = 'Proving'
    Settling = 'Settling'
    Settled = 'Settled'
    BatchingError = 'BatchingError'
    ExecutingError = 'ExecutingError'
    DaError = 'DaError'
    ProvingError = 'ProvingError'
    SettlingError = 'SettlingError'
    SettledError = 'SettledError'


class BlockProposalStatus(StrEnum):
    open = 'open'
    executing = 'executing'
    executed = 'executed'
    expired = 'expired'
    cancelled = 'cancelled'
    declined = 'declined'


class BlockTradeSideCheckResponse(Struct):
    estimated_fee: Decimal
    is_valid: bool
    post_initial_margin: Decimal
    pre_initial_margin: Decimal
    price_band_max_total_cost: Decimal | None
    price_band_min_total_cost: Decimal | None
    expires_at_sec: int | None | UnsetType = UNSET
    invalid_reason: str | None | UnsetType = UNSET
    within_price_band: bool | None | UnsetType = UNSET


class CancelAlgoOrderRequest(Struct):
    order_id: str
    subaccount_id: int


class CancelAllAlgoOrdersRequest(Struct):
    subaccount_id: int


class CancelAllAlgoOrdersResponse(StrEnum):
    ok = 'ok'


class CancelAllRequest(Struct):
    subaccount_id: int
    cancel_algo_orders: bool | UnsetType = UNSET
    cancel_trigger_orders: bool | UnsetType = UNSET


class CancelAllTriggerOrdersRequest(CancelAllAlgoOrdersRequest):
    pass


class CancelBatchQuotesRequest(Struct):
    subaccount_id: int
    label: str | UnsetType = UNSET
    nonce: str | UnsetType = UNSET
    quote_id: str | UnsetType = UNSET
    rfq_id: str | UnsetType = UNSET


class CancelBatchResult(Struct):
    cancelled_ids: list[str]


class CancelBatchRfqsRequest(Struct):
    subaccount_id: int
    label: str | UnsetType = UNSET
    nonce: str | UnsetType = UNSET
    rfq_id: str | UnsetType = UNSET


class CancelBatchRfqsResponse(CancelBatchResult):
    pass


class CancelBlockProposalRequest(Struct):
    proposal_id: str
    wallet: Address


class CancelByInstrumentRequest(Struct):
    instrument_name: str
    subaccount_id: int


class CancelByInstrumentResponse(Struct):
    cancelled_orders: int


class CancelByLabelRequest(Struct):
    label: str
    subaccount_id: int
    instrument_name: str | UnsetType = UNSET


class CancelByLabelResponse(CancelByInstrumentResponse):
    pass


class CancelByNonceRequest(Struct):
    instrument_name: str
    nonce: str
    subaccount_id: int


class CancelByNonceResponse(CancelByInstrumentResponse):
    pass


class CancelOrderRequest(Struct):
    instrument_name: str
    order_id: str
    subaccount_id: int


class CancelQuoteRequest(Struct):
    quote_id: str
    subaccount_id: int
    label: str | UnsetType = UNSET
    nonce: str | UnsetType = UNSET
    rfq_id: str | UnsetType = UNSET


class CancelReason(StrEnum):
    field_ = ''
    user_request = 'user_request'
    mmp_trigger = 'mmp_trigger'
    insufficient_margin = 'insufficient_margin'
    signed_max_fee_too_low = 'signed_max_fee_too_low'
    cancel_on_disconnect = 'cancel_on_disconnect'
    ioc_or_market_partial_fill = 'ioc_or_market_partial_fill'
    session_key_deregistered = 'session_key_deregistered'
    subaccount_withdrawn = 'subaccount_withdrawn'
    compliance = 'compliance'
    trigger_failed = 'trigger_failed'
    validation_failed = 'validation_failed'
    algo_completed = 'algo_completed'
    max_crossed_orders = 'max_crossed_orders'


class CancelRfqRequest(Struct):
    rfq_id: str
    subaccount_id: int


class CancelTriggerOrderRequest(CancelAlgoOrderRequest):
    pass


class CancelVaultRequestRequest(Struct):
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int
    vault_subaccount_id: int


class ChangeSubaccountLabelRequest(Struct):
    label: str
    subaccount_id: int


class Collateral(Struct):
    amount: str
    amount_step: str
    asset_name: str
    asset_type: str
    average_price: str
    average_price_excl_fees: str
    creation_timestamp: int
    cumulative_interest: str
    currency: str
    delta: str
    delta_currency: str
    initial_margin: str
    maintenance_margin: str
    mark_price: str
    mark_value: str
    open_orders_margin: str
    pending_interest: str
    realized_pnl: str
    realized_pnl_excl_fees: str
    total_fees: str
    unrealized_pnl: str
    unrealized_pnl_excl_fees: str


class CreateVaultRequest(Struct):
    cooldown_sec: int
    deposit_spot_asset: Address
    initial_deposit: Decimal
    initial_share_price_usd: Decimal
    management_fee_bps: int
    manager_id: int
    max_fee_usd: Decimal
    max_slippage_bps: int
    nonce: str
    performance_fee_bps: int
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int
    benchmark_asset: Address | UnsetType = UNSET


class DailyTradingStatistics(
    Struct,
    rename={
        'contract_volume_24h': 'c',
        'high_24h': 'h',
        'low_24h': 'l',
        'trade_count_24h': 'n',
        'open_interest': 'oi',
        'percent_change_24h': 'p',
        'premium_volume_24h': 'pr',
        'notional_volume_24h': 'v',
    },
):
    contract_volume_24h: Decimal
    high_24h: Decimal
    low_24h: Decimal
    trade_count_24h: int
    open_interest: Decimal
    percent_change_24h: Decimal
    premium_volume_24h: Decimal
    notional_volume_24h: Decimal


class DecodableActionType(StrEnum):
    order = 'order'
    rfq_maker = 'rfq_maker'
    rfq_taker = 'rfq_taker'
    transfer = 'transfer'
    external_transfer = 'external_transfer'
    withdrawal = 'withdrawal'
    liquidation = 'liquidation'
    set_session_key = 'set_session_key'
    update_whitelisted_recipients = 'update_whitelisted_recipients'
    delete_subaccount = 'delete_subaccount'
    vault_deposit = 'vault_deposit'
    vault_withdraw = 'vault_withdraw'
    vault_cancel = 'vault_cancel'
    vault_create = 'vault_create'
    vault_mint_shares = 'vault_mint_shares'
    vault_burn_shares = 'vault_burn_shares'
    vault_force_burn = 'vault_force_burn'


class DecodeActionRequest(Struct):
    action_type: DecodableActionType
    encoded_data: str


class DecodeActionResponse(Struct):
    action_type: DecodableActionType
    decoded: Any


class DeleteSubaccountRequest(Struct):
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: str
    subaccount_id: int


class DeleteSubaccountResponse(Struct):
    op_uuid: str
    operation_id: int


class DepositBridgeOrigin(Struct):
    rail: str
    source_chain_id: int
    source_tx_hash: str
    source_address: str | None | UnsetType = UNSET


class DepositEntry(Struct):
    amount: Decimal
    asset: str
    batch_status: BatchStatus
    batch_uuid: str
    fee: Decimal
    is_fallback: bool
    new_subaccount: bool
    operation_id: str
    subaccount_id: int
    timestamp: int
    wallet: str
    action_id: int | None | UnsetType = UNSET
    bridge_origin: DepositBridgeOrigin | None | UnsetType = UNSET
    fallback_error_code: int | None | UnsetType = UNSET
    fallback_error_data: str | None | UnsetType = UNSET
    fallback_error_message: str | None | UnsetType = UNSET
    l1_sender: str | None | UnsetType = UNSET
    l1_tx_hash: str | None | UnsetType = UNSET
    tx_hash: str | None | UnsetType = UNSET


class DepositHistoryResult(Struct):
    deposits: list[DepositEntry]


class Direction(StrEnum):
    buy = 'buy'
    sell = 'sell'


class EditSessionKeyRequest(Struct):
    public_session_key: str
    wallet: str
    ip_whitelist: list[str] | UnsetType = UNSET
    label: str | UnsetType = UNSET
    offchain_scopes: list[str] | UnsetType = UNSET


class EmptyRequest(Struct):
    pass


class Erc20Details(Struct):
    decimals: int
    underlying_erc20: str | None | UnsetType = UNSET


class ExpirySettlementPrice(Struct):
    expiry_date: str
    utc_expiry_sec: int
    price: str | None | UnsetType = UNSET


class ExternalTransferActionDataResponse(Struct):
    amount: Decimal
    asset: str
    max_fee_usd: Decimal
    new_subaccount_manager: int
    recipient_address: str
    sub_id: str
    to_subaccount_id: int


class ForceBurnRequest(Struct):
    holder: Address
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int


class ForwardedToken(Struct):
    bridge_type: str
    symbol: str
    token: str


class FundingRateCandle(Struct):
    close: str
    currency: str
    funding_rate: str
    high: str
    low: str
    open: str
    risk_universe_id: int
    timestamp: int


class FundingRateHistoryResult(Struct):
    funding_rate_history: list[FundingRateCandle]


class GetAccountRequest(Struct):
    wallet: Address


class GetAlgoOrdersRequest(CancelAllAlgoOrdersRequest):
    pass


class GetAllInstrumentsRequest(Struct):
    expired: bool
    instrument_type: AssetType
    currency: str | UnsetType = UNSET
    page: int | UnsetType = UNSET
    page_size: int | UnsetType = UNSET
    risk_universe_id: int | UnsetType = UNSET


class GetAllPortfoliosRequest(GetAccountRequest):
    pass


class GetAllReferralCodesParams(EmptyRequest):
    pass


class GetBlockProposalsRequest(GetAccountRequest):
    pass


class GetBlockTradeRequest(Struct):
    block_trade_id: str
    subaccount_id: int | UnsetType = UNSET
    wallet: str | UnsetType = UNSET


class GetBlockTradesRequest(Struct):
    direction: Direction | UnsetType = UNSET
    from_timestamp: int | UnsetType = UNSET
    instrument_name: str | UnsetType = UNSET
    page: int | UnsetType = UNSET
    page_size: int | UnsetType = UNSET
    subaccount_id: int | UnsetType = UNSET
    to_timestamp: int | UnsetType = UNSET
    wallet: str | UnsetType = UNSET


class GetCollateralsRequest(CancelAllAlgoOrdersRequest):
    pass


class GetCuratedVaultsRequest(Struct):
    wallet: str


class GetCurrencyRequest(Struct):
    currency: str


class GetDepositHistoryRequest(Struct):
    end_timestamp: int | UnsetType = UNSET
    start_timestamp: int | UnsetType = UNSET
    subaccount_id: int | UnsetType = UNSET
    wallet: str | UnsetType = UNSET


class GetErc20TransferHistoryRequest(GetDepositHistoryRequest):
    pass


class GetFundingHistoryRequest(Struct):
    end_timestamp: int | UnsetType = UNSET
    instrument_name: str | UnsetType = UNSET
    page: int | UnsetType = UNSET
    page_size: int | UnsetType = UNSET
    start_timestamp: int | UnsetType = UNSET
    subaccount_id: int | UnsetType = UNSET
    wallet: str | UnsetType = UNSET


class GetFundingRateHistoryRequest(Struct):
    instrument_name: str
    end_timestamp: int | UnsetType = UNSET
    period: int | UnsetType = UNSET
    start_timestamp: int | UnsetType = UNSET


class GetIndexChartDataRequest(Struct):
    currency: str
    end_timestamp: int
    period: int
    start_timestamp: int


class GetInstrumentRequest(Struct):
    instrument_name: str


class GetInterestHistoryRequest(GetDepositHistoryRequest):
    pass


class GetInterestRateHistoryRequest(Struct):
    currency: str
    end_timestamp: int | UnsetType = UNSET
    period: int | UnsetType = UNSET
    risk_universe_id: int | UnsetType = UNSET
    start_timestamp: int | UnsetType = UNSET


class GetLatestSignedFeedsRequest(Struct):
    currency: str | UnsetType = UNSET
    expiry: int | UnsetType = UNSET


class GetLiquidationHistoryRequest(Struct):
    end_timestamp: int | UnsetType = UNSET
    page: int | UnsetType = UNSET
    page_size: int | UnsetType = UNSET
    start_timestamp: int | UnsetType = UNSET
    subaccount_id: int | UnsetType = UNSET


class GetLiveBurnRequestsRequest(Struct):
    limit: int
    subaccount_id: int


class GetLiveIncidentsParams(EmptyRequest):
    pass


class GetLiveMintRequestsRequest(GetLiveBurnRequestsRequest):
    pass


class GetLiveVaultRequestsRequest(GetCuratedVaultsRequest):
    pass


class GetMakerProgramScoresParams(Struct):
    epoch_start_timestamp: int
    program_name: str


class GetMakerProgramsParams(EmptyRequest):
    pass


class GetMarginResponse(Struct):
    is_valid_trade: bool
    post_initial_margin: str
    post_maintenance_margin: str
    pre_initial_margin: str
    pre_maintenance_margin: str
    subaccount_id: int


class GetOnchainActionHistoryParams(Struct):
    action_type: int | UnsetType = UNSET
    end_timestamp: int | UnsetType = UNSET
    page: int | UnsetType = UNSET
    page_size: int | UnsetType = UNSET
    start_timestamp: int | UnsetType = UNSET
    wallet: str | UnsetType = UNSET


class GetOpenOrdersRequest(CancelAllAlgoOrdersRequest):
    pass


class GetOptionSettlementHistoryParams(Struct):
    subaccount_id: int | UnsetType = UNSET
    wallet: str | UnsetType = UNSET


class GetOptionSettlementPricesRequest(GetCurrencyRequest):
    pass


class GetOrderHistoryRequest(Struct):
    from_timestamp: int | UnsetType = UNSET
    page: int | UnsetType = UNSET
    page_size: int | UnsetType = UNSET
    subaccount_id: int | UnsetType = UNSET
    to_timestamp: int | UnsetType = UNSET
    wallet: str | UnsetType = UNSET


class GetOrderRequest(CancelAlgoOrderRequest):
    pass


class GetPendingDepositsParams(GetCuratedVaultsRequest):
    pass


class GetPerpImpactTwapRequest(Struct):
    currency: str
    end_time: int
    start_time: int


class GetPositionsRequest(CancelAllAlgoOrdersRequest):
    pass


class GetPublicTradeHistoryRequest(Struct):
    batch_status: BatchStatus | UnsetType = UNSET
    currency: str | UnsetType = UNSET
    from_timestamp: int | UnsetType = UNSET
    instrument_name: str | UnsetType = UNSET
    instrument_type: AssetType | UnsetType = UNSET
    page: int | UnsetType = UNSET
    page_size: int | UnsetType = UNSET
    subaccount_id: int | UnsetType = UNSET
    to_timestamp: int | UnsetType = UNSET
    trade_id: str | UnsetType = UNSET


class GetQuotesRequest(Struct):
    subaccount_id: int
    from_timestamp: int | UnsetType = 0
    page: int | UnsetType = 1
    page_size: int | UnsetType = 20
    quote_id: str | UnsetType = UNSET
    rfq_id: str | UnsetType = UNSET
    status: str | UnsetType = UNSET
    to_timestamp: int | UnsetType = 9223372036854775807


class GetReferralPerformanceParams(Struct):
    end_ms: int
    start_ms: int
    referral_code: str | UnsetType = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'
    wallet: str | UnsetType = UNSET


class GetRfqsRequest(Struct):
    subaccount_id: int
    from_timestamp: int | UnsetType = 0
    page: int | UnsetType = 1
    page_size: int | UnsetType = 20
    rfq_id: str | UnsetType = UNSET
    status: str | UnsetType = UNSET
    to_timestamp: int | UnsetType = 9223372036854775807


class GetShareholderVaultsRequest(GetCuratedVaultsRequest):
    pass


class GetSubaccountRequest(CancelAllAlgoOrdersRequest):
    pass


class GetSubaccountValueHistoryRequest(Struct):
    end_timestamp: int | UnsetType = UNSET
    page: int | UnsetType = UNSET
    page_size: int | UnsetType = UNSET
    period: int | UnsetType = UNSET
    start_timestamp: int | UnsetType = UNSET
    subaccount_id: int | UnsetType = UNSET
    wallet: str | UnsetType = UNSET


class GetSubaccountsRequest(GetAccountRequest):
    pass


class GetTickerRequest(GetInstrumentRequest):
    pass


class GetTickersRequest(Struct):
    instrument_type: AssetType
    currency: str | UnsetType = UNSET
    expiry_date: int | UnsetType = UNSET


class GetTradeHistoryRequest(Struct):
    from_timestamp: int | UnsetType = UNSET
    instrument_name: str | UnsetType = UNSET
    order_id: str | UnsetType = UNSET
    page: int | UnsetType = UNSET
    page_size: int | UnsetType = UNSET
    quote_id: str | UnsetType = UNSET
    subaccount_id: int | UnsetType = UNSET
    to_timestamp: int | UnsetType = UNSET
    wallet: str | UnsetType = UNSET


class GetTradingviewChartDataRequest(Struct):
    end_timestamp: int
    instrument_name: str
    period: int
    start_timestamp: int


class GetTransactionParams(Struct):
    op_uuid: str


class GetTransactionResult(Struct):
    data: str
    error_log: str | None | UnsetType = UNSET
    status: BatchStatus | None | UnsetType = UNSET
    transaction_hash: str | None | UnsetType = UNSET


class GetTriggerOrdersRequest(CancelAllAlgoOrdersRequest):
    pass


class GetVaultActionHistoryRequest(Struct):
    subaccount_id: int
    event_type: str | UnsetType = UNSET
    page: int | UnsetType = UNSET
    page_size: int | UnsetType = UNSET


class GetVaultRequest(CancelAllAlgoOrdersRequest):
    pass


class GetVaultRequestHistoryRequest(Struct):
    wallet: str
    page: int | UnsetType = UNSET
    page_size: int | UnsetType = UNSET


class GetVaultSharesRequest(GetCuratedVaultsRequest):
    pass


class GetVaultsRequest(Struct):
    page: int | UnsetType = 1
    page_size: int | UnsetType = 100


class GetWithdrawAddressesParams(GetAccountRequest):
    pass


class GetWithdrawalHistoryRequest(GetDepositHistoryRequest):
    pass


class IndexCandle(Struct):
    close_price: str
    high_price: str
    low_price: str
    open_price: str
    price: str
    timestamp: int
    timestamp_bucket: int


class InterestPayment(Struct):
    interest: str
    subaccount_id: int
    timestamp: int
    asset: str | None | UnsetType = UNSET


class InvalidateBlockTradeSignatureRequest(Struct):
    nonce: str
    subaccount_id: int


class LegUnpricedParams(Struct):
    amount: Decimal
    direction: Direction
    instrument_name: str


class LendingDetails(Struct):
    borrow_apy: str
    supply_apy: str
    total_borrow: str
    total_borrow_cap: str


class LiquidityRole(StrEnum):
    maker = 'maker'
    taker = 'taker'


class LiveAuction(Struct):
    estimated_bid_price: str
    estimated_discount_pnl: str
    estimated_mtm: str
    estimated_percent_bid: str
    margin_type: str
    min_price_limit: str
    risk_universe_id: int
    subaccount_balances: dict[str, str]
    subaccount_id: int
    timestamp: int
    currency: str | None | UnsetType = UNSET


class ManagerCollateral(Struct):
    address: str
    erc20: Erc20Details
    im_discount: str
    min_deposit_usd: str
    mm_discount: str
    name: str


class MarginType(StrEnum):
    SM = 'SM'
    PM2 = 'PM2'


class MarginWatchRequest(Struct):
    subaccount_id: int
    is_delayed_liquidation: bool | UnsetType = False


class MarketType(StrEnum):
    ALL = 'ALL'
    SRM_BASE_ONLY = 'SRM_BASE_ONLY'
    SRM_OPTION_ONLY = 'SRM_OPTION_ONLY'
    SRM_PERP_ONLY = 'SRM_PERP_ONLY'
    CASH = 'CASH'


class MmpConfigResult(Struct):
    currency: str
    is_frozen: bool
    mmp_amount_limit: str
    mmp_delta_limit: str
    mmp_frozen_time: int
    mmp_interval: int
    mmp_unfreeze_time: int
    subaccount_id: int


class MmpScopeRequest(Struct):
    subaccount_id: int
    currency: str | UnsetType = UNSET


class MonitorType(StrEnum):
    manual = 'manual'
    auto = 'auto'


class OffchainAckResponse(Struct):
    status: str


class OffchainKeyScope(StrEnum):
    account_info = 'account_info'
    block_trade = 'block_trade'


class Ohlc(Struct):
    close: str
    high: str
    low: str
    open: str


class OnchainActionHistoryEntry(Struct):
    acc: str
    action_id: int
    action_type: int
    action_type_label: str
    block_number: int
    data: str
    l1_sender: str
    queue: str
    status: str
    updated_at: int
    error_code: int | None | UnsetType = UNSET
    error_data: str | None | UnsetType = UNSET
    error_message: str | None | UnsetType = UNSET
    fallback_at: int | None | UnsetType = UNSET
    first_failed_at: int | None | UnsetType = UNSET
    last_failed_at: int | None | UnsetType = UNSET
    op_uuid: str | None | UnsetType = UNSET
    skip_reason: str | None | UnsetType = UNSET
    skip_reason_code: str | None | UnsetType = UNSET
    tx_hash: str | None | UnsetType = UNSET


class OpenInterestStats(Struct):
    current_open_interest: str
    interest_cap: str


class OptionDetails(Struct):
    expiry: int
    index: str
    option_type: str
    strike: str
    settlement_price: str | None | UnsetType = UNSET


class OptionPricing(
    Struct,
    rename={
        'ask_iv': 'ai',
        'bid_iv': 'bi',
        'delta': 'd',
        'discount_factor': 'df',
        'forward_price': 'f',
        'gamma': 'g',
        'iv': 'i',
        'mark_price': 'm',
        'rho': 'r',
        'theta': 't',
        'vega': 'v',
    },
):
    ask_iv: str
    bid_iv: str
    delta: str
    discount_factor: str
    forward_price: str
    gamma: str
    iv: str
    mark_price: str
    rho: str
    theta: str
    vega: str


class OptionSettlementPricesResult(Struct):
    expiries: list[ExpirySettlementPrice]


class OptionSettlementResponse(Struct):
    amount: Decimal
    expiry: int
    instrument_name: str
    option_settlement_pnl: Decimal | None
    option_settlement_pnl_excl_fees: Decimal | None
    settlement_price: Decimal
    settlement_value: Decimal
    subaccount_id: int


class OracleSignatureDataResponse(Struct):
    signatures: list[str]
    signers: list[Address]


class OrderActionDataResponse(Struct):
    asset_address: str
    asset_sub_id: str
    desired_amount: Decimal
    is_bid: bool
    limit_price: Decimal
    recipient_id: int
    worst_fee: Decimal


class OrderActionInputData(Struct):
    data: OrderActionDataResponse
    expiry: int
    module: str
    nonce: str
    owner: str
    signer: str
    subaccount_id: int


class OrderDebugResponse(Struct):
    action_hash: str
    action_typehash: str
    domain_separator: str
    encoded_data: str
    encoded_data_hashed: str
    expected_signer: str
    input_data: OrderActionInputData
    module: str
    owner: str
    typed_data_hash: str
    recovered_signer: str | None | UnsetType = UNSET


class OrderStatus(StrEnum):
    open = 'open'
    filled = 'filled'
    rejected = 'rejected'
    cancelled = 'cancelled'
    expired = 'expired'
    untriggered = 'untriggered'
    algo_active = 'algo_active'


class OrderType(StrEnum):
    limit = 'limit'
    market = 'market'


class Pagination(Struct):
    count: int
    num_pages: int


class PendingDepositBridgeOrigin(Struct):
    bridge_id: str
    bridge_status: str
    deposit_address: str
    expected_amount: str
    expires_at_ms: int
    rail: str
    source_chain_id: int
    source_tx_hash: str
    substatus: str
    token: str
    delivered_at_ms: int | None | UnsetType = UNSET
    provider_transfer_id: str | None | UnsetType = UNSET
    receiving_amount: str | None | UnsetType = UNSET
    receiving_token: str | None | UnsetType = UNSET
    receiving_tx_hash: str | None | UnsetType = UNSET
    source_address: str | None | UnsetType = UNSET


class PendingDepositEntry(Struct):
    action_type: str
    asset: str
    below_min_deposit: bool
    deposit_type: str
    manager_id: int
    status: str
    subaccount_id: int
    timestamp: int
    updated_at_ms: int
    action_id: int | None | UnsetType = UNSET
    amount: str | None | UnsetType = UNSET
    block_number: int | None | UnsetType = UNSET
    bridge_to_l1: PendingDepositBridgeOrigin | None | UnsetType = UNSET
    log_index: int | None | UnsetType = UNSET
    tx_hash: str | None | UnsetType = UNSET


class PerformanceResolution(StrEnum):
    field_1h = '1h'
    field_8h = '8h'
    field_24h = '24h'
    field_1wk = '1wk'


class PerpFeedDataResponse(Struct):
    confidence: str
    currency: str
    deadline: int
    signatures: OracleSignatureDataResponse
    spot_diff_value: str
    timestamp: int
    type: str


class PerpImpactTwapResult(Struct):
    ask_impact_diff_twap: str
    bid_impact_diff_twap: str
    currency: str
    mid_price_diff_twap: str


class PerpSettlementEventResponse(Struct):
    batch_status: BatchStatus
    batch_uuid: str
    funding: str
    instrument_name: str
    pnl: str
    subaccount_id: int
    timestamp: int
    tx_hash: str | None | UnsetType = UNSET


class PerpSettlementHistoryResponse(Struct):
    events: list[PerpSettlementEventResponse]
    pagination: Pagination


class PollQuotesRequest(GetQuotesRequest):
    pass


class PollRfqsRequest(Struct):
    subaccount_id: int
    from_timestamp: int | UnsetType = 0
    page: int | UnsetType = 1
    page_size: int | UnsetType = 20
    rfq_id: str | UnsetType = UNSET
    rfq_subaccount_id: int | UnsetType = UNSET
    status: str | UnsetType = UNSET
    to_timestamp: int | UnsetType = 9223372036854775807


class Position(Struct):
    amount: str
    amount_step: str
    average_price: str
    average_price_excl_fees: str
    creation_timestamp: int
    cumulative_funding: str
    delta: str
    gamma: str
    index_price: str
    initial_margin: str
    instrument_name: str
    instrument_type: AssetType
    maintenance_margin: str
    mark_price: str
    mark_value: str
    net_settlements: str
    open_orders_margin: str
    pending_funding: str
    realized_pnl: str
    realized_pnl_excl_fees: str
    theta: str
    total_fees: str
    unrealized_pnl: str
    unrealized_pnl_excl_fees: str
    vega: str
    leverage: str | None | UnsetType = UNSET
    liquidation_price: str | None | UnsetType = UNSET


class PricedLegParamsAndResponse(Struct):
    amount: Decimal
    direction: Direction
    instrument_name: str
    price: Decimal


class PrivateChangeSubaccountLabelResponse(ChangeSubaccountLabelRequest):
    pass


class PrivateGetAccountResponse(Struct):
    cancel_on_disconnect: bool
    fallback_subaccount_id: int
    fee_info: AccountFeeInfo
    is_rfq_maker: bool
    per_endpoint_tps: dict[str, int]
    subaccount_ids: list[int]
    wallet: str
    websocket_matching_tps: int
    websocket_non_matching_tps: int
    websocket_option_tps: int
    websocket_perp_tps: int
    whitelisted_recipients: list[str]
    creation_timestamp_sec: int | None | UnsetType = UNSET
    referral_code: str | None | UnsetType = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'


class PrivateGetCollateralsResponse(Struct):
    collaterals: list[Collateral]
    subaccount_id: int


class PrivateGetPositionsResponse(Struct):
    positions: list[Position]
    subaccount_id: int


class PrivateGetSubaccountsResponse(Struct):
    subaccount_ids: list[int]
    wallet: str


class PrivateLiquidateRequest(Struct):
    liquidate_subaccount_id: int
    nonce: str
    percent_of_acc: Decimal
    price_limit: Decimal
    signature: str
    signature_expiry_sec: int
    signer: str
    subaccount_id: int


class PrivateLiquidateResponse(DeleteSubaccountResponse):
    pass


class PrivateSetSessionKeyResponse(Struct):
    expiry_sec: int
    ip_whitelist: list[str]
    offchain_scopes: list[str]
    protocol_scopes: list[str]
    public_session_key: str
    subaccount_ids: list[int]
    label: str | None | UnsetType = UNSET


class PrivateTransferSpotExternalRequest(Struct):
    amount: Decimal
    asset_name: str
    max_fee_usd: Decimal
    new_subaccount_manager: int
    nonce: str
    recipient_address: str
    signature: str
    signature_expiry_sec: int
    signer: str
    sub_id: int
    subaccount_id: int
    to_subaccount_id: int


class PrivateTransferSpotExternalResponse(DeleteSubaccountResponse):
    pass


class PrivateTransferSpotRequest(Struct):
    amount: Decimal
    asset_name: str
    max_fee_usd: Decimal
    new_subaccount_manager: int
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: str
    sub_id: int
    subaccount_id: int
    to_subaccount_id: int


class PrivateTransferSpotResponse(DeleteSubaccountResponse):
    pass


class PrivateWithdrawRequest(Struct):
    amount_in_underlying: str
    asset_name: str
    force_batch: bool
    max_fee_usd: Decimal
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: str
    subaccount_id: int
    recipient: str | UnsetType = UNSET


class PrivateWithdrawResponse(DeleteSubaccountResponse):
    pass


class ProgramResponse(Struct):
    asset_types: list[str]
    currencies: list[str]
    end_timestamp: int
    min_notional: str
    name: str
    rewards: dict[str, str]
    start_timestamp: int


class PublicExecuteQuoteDebugRequest(Struct):
    direction: Direction
    legs: list[PricedLegParamsAndResponse]
    max_fee: Decimal
    nonce: str
    quote_id: str
    rfq_id: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int


class PublicGetBlockProposalRequest(Struct):
    proposal_id: str


class PublicGetBlockProposalsRequest(Struct):
    currency: str | UnsetType = UNSET


class PublicGetLiveAuctionsResponse(Struct):
    auctions: list[LiveAuction]


class PublicGetSubaccountsRequest(GetAccountRequest):
    pass


class PublicGetWalletRequest(CancelAllAlgoOrdersRequest):
    pass


class PublicGetWalletResponse(Struct):
    subaccount_id: int
    wallet: str


class PublicGetWalletsFromSessionKeyResponse(Struct):
    wallets: list[str]


class PublicMarginWatchResponse(Struct):
    collaterals: list[Collateral]
    currency: list[str]
    has_delayed_liquidation: bool
    initial_margin: str
    is_delayed_liquidation: bool
    maintenance_margin: str
    margin_type: str
    positions: list[Position]
    risk_universe_id: int
    subaccount_id: int
    subaccount_value: str
    valuation_timestamp: int
    regular_margin_flagged_sec: int | None | UnsetType = UNSET


class PublicSendQuoteDebugRequest(Struct):
    direction: Direction
    legs: list[PricedLegParamsAndResponse]
    max_fee: Decimal
    nonce: str
    rfq_id: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int


class PublicVaultActionResponse(Struct):
    curator_shares_minted: Decimal
    event_ts: int
    event_type: str
    holder: str
    management_shares_minted: Decimal
    nav: Decimal
    new_high_water_mark: Decimal
    old_high_water_mark: Decimal
    operation_uuid: str
    performance_shares_minted: Decimal
    protocol_shares_minted: Decimal
    share_price: Decimal
    shares_delta: Decimal
    status: str
    subaccount_id: int
    total_shares: Decimal


class PublicWithdrawDebugRequest(Struct):
    amount_in_underlying: str
    asset_name: str
    force_batch: bool
    max_fee_usd: Decimal
    nonce: str
    signature_expiry_sec: int
    signer: str
    subaccount_id: int
    recipient: str | UnsetType = UNSET


class QuoteExecuteDebugResult(Struct):
    action_hash: str
    encoded_data: str
    encoded_data_hashed: str
    encoded_legs: str
    legs_hash: str
    typed_data_hash: str


class QuoteSendDebugResult(Struct):
    action_hash: str
    encoded_data: str
    encoded_data_hashed: str
    typed_data_hash: str


class RFQCancelReason(StrEnum):
    field_ = ''
    user_request = 'user_request'
    insufficient_margin = 'insufficient_margin'
    signed_max_fee_too_low = 'signed_max_fee_too_low'
    mmp_trigger = 'mmp_trigger'
    cancel_on_disconnect = 'cancel_on_disconnect'
    session_key_deregistered = 'session_key_deregistered'
    subaccount_withdrawn = 'subaccount_withdrawn'
    rfq_no_longer_open = 'rfq_no_longer_open'
    compliance = 'compliance'
    validation_failed = 'validation_failed'


class RFQStatus(StrEnum):
    open = 'open'
    filled = 'filled'
    cancelled = 'cancelled'
    expired = 'expired'


class RPCError(Struct):
    code: int
    message: str
    data: str | None | UnsetType = UNSET


class RateFeedDataResponse(Struct):
    confidence: str
    currency: str
    deadline: int
    expiry: int
    rate: str
    signatures: OracleSignatureDataResponse
    timestamp: int


class RateLimitInfo(Struct):
    consumedPoints: int
    isFirstInDuration: bool
    msBeforeNext: int
    remainingPoints: int


class RateLimitResult(Struct):
    remaining_matching: RateLimitInfo
    remaining_non_matching: RateLimitInfo
    remaining_per_endpoint: dict[str, RateLimitInfo]
    remaining_connections: RateLimitInfo | None | UnsetType = UNSET


class ReferralPerformanceByInstrumentType(Struct):
    builder_fee: str
    fee_reward: str
    notional_volume: str
    referred_fee: str
    unique_traders_referred: int


class Referrer(Struct):
    wallet: str
    referral_code: str = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'
    receiving_wallet: str | None | UnsetType = UNSET


class RegionStatus(StrEnum):
    ok = 'ok'
    geoblocked = 'geoblocked'


class RegionStatusResponse(Struct):
    country: str
    ip: str
    status: RegionStatus


class RegisterBridgeDepositParams(Struct):
    bridge_token: str
    bridge_token_decimals: int
    deposit_address: str
    expected_amount: str
    rail: str
    source_chain_id: int
    source_token: str
    source_tx_hash: str
    wallet: str
    provider_transfer_id: str | UnsetType = UNSET
    tool: str | UnsetType = UNSET


class RegisterDepositAddressParams(Struct):
    wallet: str
    manager_id: int | UnsetType = UNSET
    subaccount_id: int | UnsetType = 0


class RegisterDepositAddressResult(Struct):
    deposit_address: str
    wallet: str
    manager_id: int | None | UnsetType = UNSET
    subaccount_id: int | None | UnsetType = UNSET


class RegisterWithdrawAddressParams(Struct):
    chain_id: int
    recipient: str
    wallet: str


class RegisterWithdrawAddressResult(Struct):
    chain_id: int
    recipient: str
    recipient_display: str
    routes: list[ForwardedToken]
    withdraw_address: str


class ReplaceQuoteRequest(Struct):
    direction: Direction
    legs: list[PricedLegParamsAndResponse]
    max_fee: Decimal
    nonce: str
    rfq_id: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int
    client: str | UnsetType = 'derive-py'
    extra_fee: Decimal | UnsetType = Decimal('0')
    label: str | UnsetType = ''
    mmp: bool | UnsetType = False
    nonce_to_cancel: str | UnsetType = UNSET
    quote_id_to_cancel: str | UnsetType = UNSET
    referral_code: str | UnsetType = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'


class RequestVaultDepositRequest(Struct):
    amount: Decimal
    deposit_spot_asset: Address
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int
    vault_subaccount_id: int


class RequestVaultWithdrawRequest(Struct):
    nonce: str
    shares_to_burn: Decimal
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int
    vault_subaccount_id: int


class Rfq(Struct):
    ask_total_cost: Decimal | None
    bid_total_cost: Decimal | None
    cancel_reason: RFQCancelReason
    creation_timestamp: int
    filled_pct: Decimal
    label: str
    last_update_timestamp: int
    legs: list[LegUnpricedParams]
    mark_total_cost: Decimal | None
    max_total_cost: Decimal | None
    min_total_cost: Decimal | None
    partial_fill_step: Decimal
    rfq_id: str
    status: RFQStatus
    subaccount_id: int
    total_cost: Decimal | None
    valid_until: int
    wallet: Address
    counterparties: list[Address] | None | UnsetType = UNSET
    filled_direction: Direction | None | UnsetType = UNSET


class RfqGetBestQuoteRequest(Struct):
    subaccount_id: int
    client: str | UnsetType = 'derive-py'
    direction: Direction | UnsetType = Direction('buy')
    extra_fee: Decimal | UnsetType = Decimal('0')
    legs: list[LegUnpricedParams] | UnsetType = field(default_factory=list)
    rfq_id: str | UnsetType = UNSET


class RfqLegResponse(Struct):
    amount: Decimal
    asset_address: str
    asset_sub_id: str
    price: Decimal


class RfqMakerActionDataResponse(Struct):
    max_fee: Decimal
    trades: list[RfqLegResponse]


class RfqTakerActionDataResponse(Struct):
    max_fee: Decimal
    order_hash: str


class RiskUniverseManager(Struct):
    collaterals: list[ManagerCollateral]
    instruments: list[str]
    manager_id: int
    margin_type: MarginType


class ScoreBreakdown(Struct):
    coverage_score: str
    holder_boost: str
    quality_score: str
    total_score: str
    volume: str
    volume_multiplier: str
    wallet: str


class SecurityModuleDetails(Struct):
    cash_asset: str
    cash_currency: str
    subaccount_id: int


class SendBlockProposalRequest(Struct):
    direction: Direction
    legs: list[PricedLegParamsAndResponse]
    max_fee: Decimal
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int
    listed: bool | UnsetType = False
    recipient_wallet: Address | UnsetType = UNSET


class SendQuoteRequest(Struct):
    direction: Direction
    legs: list[PricedLegParamsAndResponse]
    max_fee: Decimal
    nonce: str
    rfq_id: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int
    client: str | UnsetType = 'derive-py'
    extra_fee: Decimal | UnsetType = Decimal('0')
    label: str | UnsetType = ''
    mmp: bool | UnsetType = False
    referral_code: str | UnsetType = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'


class SendRfqRequest(Struct):
    legs: list[LegUnpricedParams]
    subaccount_id: int
    client: str | UnsetType = 'derive-py'
    counterparties: list[str] | UnsetType = UNSET
    extra_fee: Decimal | UnsetType = Decimal('0')
    label: str | UnsetType = ''
    max_total_cost: Decimal | UnsetType = UNSET
    min_total_cost: Decimal | UnsetType = UNSET
    partial_fill_step: Decimal | UnsetType = Decimal('1')
    referral_code: str | UnsetType = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'


class SessionKey(Struct):
    expiry_sec: int
    ip_whitelist: list[str]
    label: str
    offchain_scopes: list[str]
    protocol_scopes: list[str]
    public_session_key: str
    registered_sec: int
    subaccount_ids: list[int]


class SessionKeysRequest(GetCuratedVaultsRequest):
    pass


class SetMmpConfigRequest(Struct):
    currency: str
    mmp_frozen_time: int
    mmp_interval: int
    subaccount_id: int
    mmp_amount_limit: Decimal | UnsetType = Decimal('0')
    mmp_delta_limit: Decimal | UnsetType = Decimal('0')


class SetMmpConfigResponse(Struct):
    currency: str
    mmp_amount_limit: str
    mmp_delta_limit: str
    mmp_frozen_time: int
    mmp_interval: int
    subaccount_id: int


class SetSessionKeyActionDataResponse(Struct):
    expiry_sec: int
    scopes: list[str]
    session_key: str
    subaccounts: list[int]


class SetSessionKeyActionInputData(Struct):
    data: SetSessionKeyActionDataResponse
    expiry: int
    module: str
    nonce: str
    owner: str
    signer: str
    subaccount_id: int


class SetSessionKeyDebugResponse(Struct):
    action_hash: str
    action_typehash: str
    domain_separator: str
    encoded_data: str
    encoded_data_hashed: str
    expected_signer: str
    input_data: SetSessionKeyActionInputData
    module: str
    owner: str
    typed_data_hash: str
    recovered_signer: str | None | UnsetType = UNSET


class SetSessionKeyRequest(Struct):
    expiry_sec: int
    nonce: str
    offchain_scopes: list[str]
    protocol_scopes: list[str]
    public_session_key: str
    signature: str
    signature_expiry_sec: int
    signer: str
    wallet: str
    ip_whitelist: list[str] | UnsetType = UNSET
    label: str | UnsetType = UNSET
    subaccount_ids: list[int] | UnsetType = UNSET


class SettledTrade(Struct):
    block_trade_id: str | None
    direction: Direction
    expected_rebate: Decimal
    extra_fee: Decimal
    index_price: Decimal
    instrument_name: str
    liquidity_role: LiquidityRole
    mark_price: Decimal
    quote_id: str | None
    realized_pnl: Decimal
    realized_pnl_excl_fees: Decimal
    rfq_id: str | None
    subaccount_id: int
    timestamp: int
    trade_amount: Decimal
    trade_fee: Decimal
    trade_id: str
    trade_price: Decimal
    tx_hash: str
    wallet: str
    batch_status: BatchStatus | None | UnsetType = UNSET


class Severity(StrEnum):
    low = 'low'
    medium = 'medium'
    high = 'high'


class SignedBlockTradeSideRequest(Struct):
    direction: Direction
    legs: list[PricedLegParamsAndResponse]
    max_fee: Decimal
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int
    client: str | UnsetType = 'derive-py'
    extra_fee: Decimal | UnsetType = Decimal('0')
    label: str | UnsetType = ''
    referral_code: str | UnsetType = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'


class SignedTransferQuoteRequest(Struct):
    direction: Direction
    legs: list[PricedLegParamsAndResponse]
    max_fee: Decimal
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int


class SimulateBlockTradeRequest(Struct):
    direction: Direction
    legs: list[PricedLegParamsAndResponse]
    subaccount_id: int
    extra_fee: Decimal | UnsetType = Decimal('0')


class SimulatedCollateralRequest(Struct):
    amount: Decimal
    asset_name: str


class SimulatedPositionRequest(Struct):
    amount: Decimal
    instrument_name: str
    entry_price: Decimal | UnsetType = UNSET


class SpotFeedDataResponse(Struct):
    confidence: str
    currency: str
    deadline: int
    price: str
    signatures: OracleSignatureDataResponse
    timestamp: int
    feed_source_type: str | None | UnsetType = UNSET


class SpotPublicDetails(Struct):
    borrow_index: str
    decimals: int
    supply_index: str
    underlying_erc20_address: str


class SpotUniverse(Struct):
    oi: OpenInterestStats
    pm2_im_discount: str
    pm2_mm_discount: str
    risk_universe_id: int
    srm_im_discount: str
    srm_mm_discount: str
    lending: LendingDetails | None | UnsetType = UNSET


class SrmPerpMarginRequirements(Struct):
    im_perp_req: str
    max_leverage: str
    mm_perp_req: str


class SubaccountValueEntry(Struct):
    currency: str
    initial_margin: Decimal
    maintenance_margin: Decimal
    margin_type: str
    subaccount_id: int
    subaccount_value: Decimal
    timestamp: int


class SubaccountValueHistoryResult(Struct):
    pagination: Pagination
    subaccount_value_history: list[SubaccountValueEntry]


class TickerSlimSnapshot(
    Struct,
    rename={
        'best_ask_amount': 'A',
        'best_bid_amount': 'B',
        'index_price': 'I',
        'mark_price': 'M',
        'best_ask_price': 'a',
        'best_bid_price': 'b',
        'max_price': 'maxp',
        'min_price': 'minp',
        'timestamp': 't',
        'funding_rate': 'f',
    },
):
    best_ask_amount: str
    best_bid_amount: str
    index_price: str
    mark_price: str
    best_ask_price: str
    best_bid_price: str
    max_price: str
    min_price: str
    stats: DailyTradingStatistics
    timestamp: int
    funding_rate: str | None | UnsetType = UNSET
    option_pricing: OptionPricing | None | UnsetType = UNSET


class TimeInForce(StrEnum):
    gtc = 'gtc'
    post_only = 'post_only'
    fok = 'fok'
    ioc = 'ioc'


class Trade(Struct):
    block_trade_id: str | None
    direction: Direction
    expected_rebate: Decimal
    extra_fee: Decimal
    index_price: Decimal
    instrument_name: str
    is_transfer: bool
    liquidity_role: LiquidityRole
    mark_price: Decimal
    op_uuid: str
    order_id: str
    quote_id: str | None
    realized_pnl: Decimal
    realized_pnl_excl_fees: Decimal
    rfq_id: str | None
    subaccount_id: int
    timestamp: int
    trade_amount: Decimal
    trade_fee: Decimal
    trade_id: str
    trade_price: Decimal
    batch_status: BatchStatus | None | UnsetType = UNSET
    label: str | UnsetType = ''
    tx_hash: str | None | UnsetType = UNSET


class TradeHistoryResponse(Struct):
    block_trade_id: str | None
    direction: Direction
    expected_rebate: Decimal
    extra_fee: Decimal
    index_price: Decimal
    instrument_name: str
    is_transfer: bool
    label: str
    liquidity_role: LiquidityRole
    mark_price: Decimal
    op_uuid: str
    order_id: str
    quote_id: str | None
    realized_pnl: Decimal
    realized_pnl_excl_fees: Decimal
    rfq_id: str | None
    subaccount_id: int
    timestamp: int
    trade_amount: Decimal
    trade_fee: Decimal
    trade_id: str
    trade_price: Decimal
    batch_status: BatchStatus | None | UnsetType = UNSET
    tx_hash: str | None | UnsetType = UNSET


class TradingviewCandle(Struct):
    close_price: str
    high_price: str
    low_price: str
    open_price: str
    timestamp: int
    timestamp_bucket: int
    volume_contracts: str
    volume_usd: str


class TransferActionDataResponse(Struct):
    amount: Decimal
    asset: str
    max_fee_usd: Decimal
    new_subaccount_manager: int
    sub_id: str
    to_subaccount_id: int


class TransferEntry(Struct):
    amount: Decimal
    asset: str
    batch_status: BatchStatus
    batch_uuid: str
    fee: Decimal
    from_subaccount_id: int
    from_wallet: str
    is_outgoing: bool
    operation_id: str
    timestamp: int
    to_subaccount_id: int
    to_wallet: str
    tx_hash: str | None | UnsetType = UNSET


class TransferHistoryResult(Struct):
    transfers: list[TransferEntry]


class TransferPositionsMakerActionInputData(Struct):
    data: RfqMakerActionDataResponse
    expiry: int
    module: str
    nonce: str
    owner: str
    signer: str
    subaccount_id: int


class TransferPositionsMakerDebugResponse(Struct):
    action_hash: str
    action_typehash: str
    domain_separator: str
    encoded_data: str
    encoded_data_hashed: str
    expected_signer: str
    input_data: TransferPositionsMakerActionInputData
    module: str
    owner: str
    typed_data_hash: str
    recovered_signer: str | None | UnsetType = UNSET


class TransferPositionsRequest(Struct):
    maker_params: SignedTransferQuoteRequest
    taker_params: SignedTransferQuoteRequest
    wallet: Address


class TransferPositionsTakerActionInputData(Struct):
    data: RfqTakerActionDataResponse
    expiry: int
    module: str
    nonce: str
    owner: str
    signer: str
    subaccount_id: int


class TransferPositionsTakerDebugResponse(Struct):
    action_hash: str
    action_typehash: str
    domain_separator: str
    encoded_data: str
    encoded_data_hashed: str
    expected_signer: str
    input_data: TransferPositionsTakerActionInputData
    module: str
    owner: str
    typed_data_hash: str
    recovered_signer: str | None | UnsetType = UNSET


class TransferSpotActionInputData(Struct):
    data: TransferActionDataResponse
    expiry: int
    module: str
    nonce: str
    owner: str
    signer: str
    subaccount_id: int


class TransferSpotDebugResponse(Struct):
    action_hash: str
    action_typehash: str
    domain_separator: str
    encoded_data: str
    encoded_data_hashed: str
    expected_signer: str
    input_data: TransferSpotActionInputData
    module: str
    owner: str
    typed_data_hash: str
    recovered_signer: str | None | UnsetType = UNSET


class TransferSpotExternalActionInputData(Struct):
    data: ExternalTransferActionDataResponse
    expiry: int
    module: str
    nonce: str
    owner: str
    signer: str
    subaccount_id: int


class TransferSpotExternalDebugResponse(Struct):
    action_hash: str
    action_typehash: str
    domain_separator: str
    encoded_data: str
    encoded_data_hashed: str
    expected_signer: str
    input_data: TransferSpotExternalActionInputData
    module: str
    owner: str
    typed_data_hash: str
    recovered_signer: str | None | UnsetType = UNSET


class TriggerPriceType(StrEnum):
    mark = 'mark'
    index = 'index'  # type: ignore


class TriggerType(StrEnum):
    stoploss = 'stoploss'
    takeprofit = 'takeprofit'


class UniverseManagers(Struct):
    risk_universe_id: int
    pm: int | None | UnsetType = UNSET
    risk_universe_name: str | None | UnsetType = UNSET
    sm: int | None | UnsetType = UNSET


class UpdateVaultInfoRequest(Struct):
    subaccount_id: int
    description: str | UnsetType = UNSET
    mtm_cap: Decimal | UnsetType = UNSET
    name: str | UnsetType = UNSET
    whitelist_only: bool | UnsetType = UNSET


class UpdateWhitelistedRecipientsActionDataResponse(Struct):
    add: list[str]
    remove: list[str]


class UpdateWhitelistedRecipientsActionInputData(Struct):
    data: UpdateWhitelistedRecipientsActionDataResponse
    expiry: int
    module: str
    nonce: str
    owner: str
    signer: str
    subaccount_id: int


class UpdateWhitelistedRecipientsDebugResponse(Struct):
    action_hash: str
    action_typehash: str
    domain_separator: str
    encoded_data: str
    encoded_data_hashed: str
    expected_signer: str
    input_data: UpdateWhitelistedRecipientsActionInputData
    module: str
    owner: str
    typed_data_hash: str
    recovered_signer: str | None | UnsetType = UNSET


class UpdateWhitelistedRecipientsRequest(Struct):
    add: list[str]
    nonce: str
    remove: list[str]
    signature: str
    signature_expiry_sec: int
    signer: str
    wallet: str


class UpdateWhitelistedRecipientsResponse(Struct):
    op_uuid: str
    operation_id: int
    whitelisted_recipients: list[str]


class VaultActionResponse(Struct):
    after_shares: Decimal
    amount: Decimal
    before_shares: Decimal
    creation_timestamp_ms: int
    entry_price: Decimal
    error_reason: str
    event_ts: int
    event_type: str
    exit_price: Decimal
    operation_id: int
    operation_uuid: str
    share_price: Decimal
    shares_delta: Decimal
    shares_requested: Decimal
    status: str
    user_action_hash: str
    vault_nonce: str
    vault_subaccount_id: int
    wallet: str


class VaultConfig(Struct):
    cooldown_sec: int
    deposit_spot_asset: Address
    management_fee_bps: int
    max_slippage_bps: int
    performance_fee_bps: int
    benchmark_asset: Address | None | UnsetType = UNSET


class VaultCreateResponse(DeleteSubaccountResponse):
    pass


class VaultDepositHold(Struct):
    amount: str
    asset_name: str
    currency: str
    vault_id: int


class VaultForceBurnResponse(DeleteSubaccountResponse):
    pass


class VaultIdsResponse(Struct):
    subaccount_ids: list[int]


class VaultPerformancePointResponse(Struct):
    benchmark_price: Decimal | None
    curator_shares: Decimal
    global_hwm: Decimal
    nav: Decimal | None
    nav_benchmark: Decimal | None
    share_price: Decimal
    total_shares: Decimal
    ts: int


class VaultRequestId(Struct):
    vault_nonce: str
    vault_subaccount_id: int
    wallet: Address


class VaultSettleResponse(DeleteSubaccountResponse):
    pass


class VerifyBlockTradeRequest(Struct):
    direction: Direction
    legs: list[PricedLegParamsAndResponse]
    max_fee: Decimal
    nonce: str
    role: LiquidityRole
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int
    client: str | UnsetType = 'derive-py'
    extra_fee: Decimal | UnsetType = Decimal('0')
    label: str | UnsetType = ''
    referral_code: str | UnsetType = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'


class VolSVIParamDataResponse(Struct):
    SVI_a: str
    SVI_b: str
    SVI_fwd: str
    SVI_m: str
    SVI_refTau: str
    SVI_rho: str
    SVI_sigma: str


class WithdrawAddressEntry(Struct):
    address_kind: AddressKind
    chain_id: int
    recipient: str
    recipient_display: str
    whitelisted: bool
    withdraw_address: str


class WithdrawalForwardStatus(StrEnum):
    delivered = 'delivered'
    awaiting_payout = 'awaiting_payout'
    pending = 'pending'
    held = 'held'
    in_flight = 'in_flight'
    failed = 'failed'
    recovered = 'recovered'


class AcceptBlockProposalRequest(Struct):
    max_fee: Decimal
    nonce: str
    proposal_id: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int


class Action(Struct):
    data: list[int]
    expiry: int
    module: Address
    nonce: int
    owner: Address
    signer: Address
    subaccount_id: int


class AssetUniverse(Struct):
    oi: OpenInterestStats
    risk_universe_id: int
    risk_universe_name: str | None | UnsetType = UNSET
    srm_perp_margin_requirements: SrmPerpMarginRequirements | None | UnsetType = UNSET


class AuctionHistory(Struct):
    auction_id: str
    auction_type: AuctionType
    bids: list[AuctionBidEvent]
    fee: str
    risk_universe_id: int
    start_timestamp: int
    subaccount_id: int
    tx_hash: str
    end_timestamp: int | None | UnsetType = UNSET


class BatchCancelResult(Struct):
    order_id: str
    status: BatchCancelStatus
    error: RPCError | None | UnsetType = UNSET


class BatchOrderResult(Struct):
    cancelled_order_id: str | None
    limit_price: Decimal | None
    nonce: str
    order_id: str | None
    status: BatchOrderStatus
    error: RPCError | None | UnsetType = UNSET


class BlockProposalPrivateResponse(Struct):
    block_trade_id: str | None
    creation_timestamp: int
    currency: str
    direction: Direction
    expires_at_sec: int
    last_update_timestamp: int
    legs: list[PricedLegParamsAndResponse]
    listed: bool
    maker_wallet: Address
    proposal_id: str
    risk_universe_id: int
    status: BlockProposalStatus
    recipient_wallet: Address | None | UnsetType = UNSET


class BlockProposalResultPublic(Struct):
    block_trade_id: str | None
    creation_timestamp: int
    currency: str
    direction: Direction
    expires_at_sec: int
    last_update_timestamp: int
    legs: list[PricedLegParamsAndResponse]
    listed: bool
    proposal_id: str
    risk_universe_id: int
    status: BlockProposalStatus


class BlockTradeExecuteResponse(Struct):
    block_trade_id: str
    maker_trades: list[Trade]
    taker_trades: list[Trade]


class BlockTradeHistoryResponse(Struct):
    block_trade_id: str
    liquidity_role: LiquidityRole
    timestamp: int
    trades: list[TradeHistoryResponse]


class BurnSharesRequest(Struct):
    nonce: str
    request_id: VaultRequestId
    share_price: Decimal
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int
    withdraw_hash: str


class CreateOrderRequest(Struct):
    amount: Decimal
    direction: Direction
    instrument_name: str
    limit_price: Decimal
    max_fee: Decimal
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: str
    subaccount_id: int
    algo_duration_sec: int | UnsetType = UNSET
    algo_num_slices: int | UnsetType = UNSET
    algo_type: AlgoType | UnsetType = UNSET
    client: str | UnsetType = 'derive-py'
    extra_fee: Decimal | UnsetType = UNSET
    is_atomic_signing: bool | UnsetType = UNSET
    label: str | UnsetType = UNSET
    mmp: bool | UnsetType = UNSET
    order_type: OrderType | UnsetType = OrderType('limit')
    reduce_only: bool | UnsetType = UNSET
    referral_code: str | UnsetType = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'
    reject_post_only: bool | UnsetType = UNSET
    reject_timestamp: int | UnsetType = UNSET
    time_in_force: TimeInForce | UnsetType = TimeInForce('gtc')
    trigger_price: Decimal | UnsetType = UNSET
    trigger_price_type: TriggerPriceType | UnsetType = UNSET
    trigger_type: TriggerType | UnsetType = UNSET


class ExecuteBlockTradeRequest(Struct):
    maker_params: SignedBlockTradeSideRequest
    taker_params: SignedBlockTradeSideRequest


class ExecuteQuoteRequest(Struct):
    direction: Direction
    legs: list[PricedLegParamsAndResponse]
    max_fee: Decimal
    nonce: str
    quote_id: str
    rfq_id: str
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int
    client: str | UnsetType = 'derive-py'
    enable_taker_protection: bool | UnsetType = False
    label: str | UnsetType = ''
    referral_code: str | UnsetType = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'


class ForwardFeedDataResponse(Struct):
    confidence: str
    currency: str
    deadline: int
    expiry: int
    fwd_diff: str
    signatures: OracleSignatureDataResponse
    spot_aggregate_latest: str
    spot_aggregate_start: str
    timestamp: int


class FundingFeedDataResponse(Struct):
    confidence: str
    currency: str
    deadline: int
    funding_rate: str
    signatures: OracleSignatureDataResponse
    timestamp: int


class GetMakerProgramScoresResponse(Struct):
    program: ProgramResponse
    scores: list[ScoreBreakdown]
    total_score: str
    total_volume: str


class GetMakerRfqHistoryRequest(Struct):
    subaccount_id: int
    from_timestamp: int | UnsetType = UNSET
    page: int | UnsetType = 1
    page_size: int | UnsetType = 20
    rfq_id: str | UnsetType = UNSET
    rfq_subaccount_id: int | UnsetType = UNSET
    status: RFQStatus | UnsetType = UNSET
    to_timestamp: int | UnsetType = 9223372036854775807


class GetOnchainActionHistoryResponse(Struct):
    actions: list[OnchainActionHistoryEntry]
    pagination: Pagination


class GetPendingDepositsResult(Struct):
    pending_deposits: list[PendingDepositEntry]
    wallet: str


class GetReferralPerformanceResult(Struct):
    fee_share_percentage: str
    rewards: dict[str, dict[str, dict[str, ReferralPerformanceByInstrumentType]]]
    stdrv_balance: str
    total_builder_fee_collected: str
    total_fee_rewards: str
    total_notional_volume: str
    total_referred_fees: str
    referral_code: str = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'


class GetTickersResponse(Struct):
    tickers: dict[str, TickerSlimSnapshot]


class GetVaultPerformanceHistoryRequest(Struct):
    resolution: PerformanceResolution
    subaccount_id: int
    from_: int | UnsetType = field(name='from', default=UNSET)
    limit: int | UnsetType = UNSET
    to: int | UnsetType = UNSET


class GetWalletsFromSessionKeyRequest(Struct):
    public_session_key: str
    scope: OffchainKeyScope | UnsetType = UNSET


class GetWithdrawAddressesResult(Struct):
    withdraw_addresses: list[WithdrawAddressEntry]


class IncidentResponse(Struct):
    creation_timestamp_sec: int
    label: str
    message: str
    monitor_type: MonitorType
    severity: Severity


class InterestHistoryResult(Struct):
    events: list[InterestPayment]


class InterestRateCandle(Struct):
    borrow_apy: Ohlc
    risk_universe_id: int
    supply_apy: Ohlc
    timestamp: int
    total_borrow: str
    total_supply: str


class InterestRateHistoryResult(Struct):
    interest_rate_history: list[InterestRateCandle]


class LiquidationHistoryResult(Struct):
    auctions: list[AuctionHistory]
    pagination: Pagination


class MintSharesRequest(Struct):
    deposit_hash: str
    nonce: str
    request_id: VaultRequestId
    share_price: Decimal
    signature: str
    signature_expiry_sec: int
    signer: Address
    subaccount_id: int


class OptionSettlementHistoryResponse(Struct):
    settlements: list[OptionSettlementResponse]


class Order(Struct):
    amount: Decimal
    average_price: Decimal
    creation_timestamp: int
    direction: Direction
    extra_fee: Decimal
    filled_amount: Decimal
    instrument_name: str
    is_transfer: bool
    last_update_timestamp: int
    limit_price: Decimal
    max_fee: Decimal
    mmp: bool
    nonce: str
    order_fee: Decimal
    order_id: str
    order_status: OrderStatus
    order_type: OrderType
    quote_id: str | None
    replaced_order_id: str | None
    signature: str
    signature_expiry_sec: int
    signed_limit_price: Decimal | None
    signer: str
    subaccount_id: int
    time_in_force: TimeInForce
    trigger_price: Decimal | None
    algo_duration_sec: int | None | UnsetType = UNSET
    algo_num_slices: int | None | UnsetType = UNSET
    algo_slices_completed: int | None | UnsetType = UNSET
    algo_type: AlgoType | None | UnsetType = UNSET
    cancel_reason: CancelReason | UnsetType = CancelReason('')
    label: str | UnsetType = ''
    trigger_price_type: TriggerPriceType | None | UnsetType = UNSET
    trigger_reject_message: str | None | UnsetType = UNSET
    trigger_type: TriggerType | None | UnsetType = UNSET


class OrderCreatedResponse(Struct):
    order: Order
    trades: list[Trade]


class OrderQuoteRequest(Struct):
    amount: Decimal
    direction: Direction
    instrument_name: str
    limit_price: Decimal
    max_fee: Decimal
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: str
    subaccount_id: int
    client: str | UnsetType = 'derive-py'
    extra_fee: Decimal | UnsetType = UNSET
    is_atomic_signing: bool | UnsetType = False
    label: str | UnsetType = ''
    mmp: bool | UnsetType = False
    order_type: OrderType | UnsetType = OrderType('limit')
    reduce_only: bool | UnsetType = False
    referral_code: str | UnsetType = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'
    reject_post_only: bool | UnsetType = True
    reject_timestamp: int | UnsetType = 9223372036854775807
    time_in_force: TimeInForce | UnsetType = TimeInForce('gtc')
    trigger_price: Decimal | UnsetType = UNSET
    trigger_price_type: TriggerPriceType | UnsetType = UNSET
    trigger_type: TriggerType | UnsetType = UNSET


class OrderQuoteResponse(Struct):
    estimated_fee: str
    estimated_fill_amount: str
    estimated_fill_price: str
    estimated_order_status: OrderStatus
    estimated_realized_pnl: str
    estimated_realized_pnl_excl_fees: str
    is_valid: bool
    post_initial_margin: str
    pre_initial_margin: str
    suggested_max_fee: str
    invalid_reason: str | None | UnsetType = UNSET
    max_amount: str | None | UnsetType = UNSET
    post_liquidation_price: str | None | UnsetType = UNSET


class PaginatedBlockTradesResult(Struct):
    block_trades: list[BlockTradeHistoryResponse]
    pagination: Pagination


class PaginatedOrdersResult(Struct):
    orders: list[Order]
    pagination: Pagination
    subaccount_id: int


class PaginatedTradesResult(Struct):
    pagination: Pagination
    subaccount_id: int
    trades: list[TradeHistoryResponse]


class PaginatedVaultActionHistory(Struct):
    events: list[PublicVaultActionResponse]
    pagination: Pagination
    subaccount_id: int


class PaginatedVaultRequestHistory(Struct):
    actions: list[VaultActionResponse]
    pagination: Pagination
    wallet: str


class PerpDetails(Struct):
    aggregate_funding: str
    funding_rate: str
    index: str
    max_rate_per_hour: str
    min_rate_per_hour: str
    srm_perp_margin_requirements: SrmPerpMarginRequirements | None | UnsetType = UNSET


class PrivateGetMarginRequest(Struct):
    subaccount_id: int
    is_delayed_liquidation: bool | UnsetType = False
    simulated_collateral_changes: list[SimulatedCollateralRequest] | UnsetType = UNSET
    simulated_position_changes: list[SimulatedPositionRequest] | UnsetType = UNSET


class PrivateSessionKeysResponse(Struct):
    public_session_keys: list[SessionKey]


class ProtocolVault(Struct):
    closed: bool
    config: VaultConfig
    global_hwm: Decimal
    last_fee_settled_at_sec: int
    protocol_fee_share_bps: int
    subaccount_id: int
    total_shares: Decimal


class PublicGetMarginRequest(Struct):
    margin_type: str
    simulated_collaterals: list[SimulatedCollateralRequest]
    simulated_positions: list[SimulatedPositionRequest]
    market: str | UnsetType = UNSET
    simulated_collateral_changes: list[SimulatedCollateralRequest] | UnsetType = UNSET
    simulated_position_changes: list[SimulatedPositionRequest] | UnsetType = UNSET


class PublicQuote(Struct):
    cancel_reason: RFQCancelReason
    creation_timestamp: int
    direction: Direction
    fill_pct: Decimal
    last_update_timestamp: int
    legs: list[PricedLegParamsAndResponse]
    legs_hash: str
    liquidity_role: LiquidityRole
    quote_id: str
    rfq_id: str
    status: RFQStatus
    subaccount_id: int
    wallet: Address


class PublicRfq(Struct):
    cancel_reason: RFQCancelReason
    creation_timestamp: int
    fill_rate: Decimal | None
    filled_pct: Decimal
    last_update_timestamp: int
    legs: list[LegUnpricedParams]
    partial_fill_step: Decimal
    recent_fill_rate: Decimal | None
    rfq_id: str
    status: RFQStatus
    subaccount_id: int
    total_cost: Decimal | None
    valid_until: int
    wallet: Address
    filled_direction: Direction | None | UnsetType = UNSET


class PublicTradesResult(Struct):
    pagination: Pagination
    trades: list[SettledTrade]


class Quote(Struct):
    cancel_reason: RFQCancelReason
    creation_timestamp: int
    direction: Direction
    extra_fee: Decimal
    fee: Decimal
    fill_pct: Decimal
    is_transfer: bool
    label: str
    last_update_timestamp: int
    legs: list[PricedLegParamsAndResponse]
    legs_hash: str
    liquidity_role: LiquidityRole
    max_fee: Decimal
    mmp: bool
    nonce: str
    quote_id: str
    rfq_id: str
    signature_expiry_sec: int
    status: RFQStatus
    subaccount_id: int
    batch_status: BatchStatus | None | UnsetType = UNSET
    tx_hash: str | None | UnsetType = UNSET


class QuoteExecuteResponse(Struct):
    cancel_reason: RFQCancelReason
    creation_timestamp: int
    direction: Direction
    extra_fee: Decimal
    fee: Decimal
    fill_pct: Decimal
    is_transfer: bool
    label: str
    last_update_timestamp: int
    legs: list[PricedLegParamsAndResponse]
    legs_hash: str
    liquidity_role: LiquidityRole
    max_fee: Decimal
    mmp: bool
    nonce: str
    quote_id: str
    rfq_filled_pct: Decimal
    rfq_id: str
    signature_expiry_sec: int
    status: RFQStatus
    subaccount_id: int


class QuoteGetResponse(Struct):
    pagination: Pagination
    quotes: list[Quote]


class QuotePollResponse(Struct):
    pagination: Pagination
    quotes: list[PublicQuote]


class QuoteReplaceResponse(Struct):
    cancelled_quote: Quote
    create_quote_error: RPCError | None | UnsetType = UNSET
    quote: Quote | None | UnsetType = UNSET


class RFQGetResponse(Struct):
    pagination: Pagination
    rfqs: list[Rfq]


class RFQPollResponse(Struct):
    pagination: Pagination
    rfqs: list[PublicRfq]


class RejectDepositRequestRequest(Struct):
    request_id: VaultRequestId
    subaccount_id: int
    reason: str | UnsetType = UNSET


class ReplaceOrderRequest(Struct):
    amount: Decimal
    direction: Direction
    instrument_name: str
    limit_price: Decimal
    max_fee: Decimal
    nonce: str
    signature: str
    signature_expiry_sec: int
    signer: str
    subaccount_id: int
    algo_duration_sec: int | UnsetType = UNSET
    algo_num_slices: int | UnsetType = UNSET
    algo_type: AlgoType | UnsetType = UNSET
    client: str | UnsetType = 'derive-py'
    expected_filled_amount: Decimal | UnsetType = UNSET
    extra_fee: Decimal | UnsetType = UNSET
    is_atomic_signing: bool | UnsetType = UNSET
    label: str | UnsetType = UNSET
    mmp: bool | UnsetType = UNSET
    nonce_to_cancel: str | UnsetType = UNSET
    order_id_to_cancel: str | UnsetType = UNSET
    order_type: OrderType | UnsetType = OrderType('limit')
    reduce_only: bool | UnsetType = UNSET
    referral_code: str | UnsetType = '0x9135BA0f495244dc0A5F029b25CDE95157Db89AD'
    reject_post_only: bool | UnsetType = UNSET
    reject_timestamp: int | UnsetType = UNSET
    time_in_force: TimeInForce | UnsetType = TimeInForce('gtc')
    trigger_price: Decimal | UnsetType = UNSET
    trigger_price_type: TriggerPriceType | UnsetType = UNSET
    trigger_type: TriggerType | UnsetType = UNSET


class ReplaceOrderResponse(Struct):
    cancelled_order: Order
    create_order_error: RPCError | None | UnsetType = UNSET
    order: Order | None | UnsetType = UNSET
    trades: list[Trade] | None | UnsetType = UNSET


class RfqGetBestQuoteResponse(Struct):
    direction: Direction
    down_liquidation_price: Decimal | None
    estimated_fee: Decimal
    estimated_realized_pnl: Decimal
    estimated_realized_pnl_excl_fees: Decimal
    estimated_total_cost: Decimal
    filled_pct: Decimal
    is_valid: bool
    orderbook_total_cost: Decimal | None
    post_initial_margin: Decimal
    post_liquidation_price: Decimal | None
    pre_initial_margin: Decimal
    suggested_max_fee: Decimal
    up_liquidation_price: Decimal | None
    best_quote: PublicQuote | None | UnsetType = UNSET
    invalid_reason: str | None | UnsetType = UNSET


class RiskUniverse(Struct):
    managers: list[RiskUniverseManager]
    risk_universe_id: int
    security_module: SecurityModuleDetails
    description: str | None | UnsetType = UNSET
    name: str | None | UnsetType = UNSET


class SignedAction(Struct):
    action: Action
    signature: list[int]


class SpotAssetEntry(Struct):
    address: str
    erc20: Erc20Details
    min_deposit_usd: str
    name: str
    universes: list[SpotUniverse]


class Subaccount(Struct):
    collaterals: list[Collateral]
    collaterals_initial_margin: str
    collaterals_maintenance_margin: str
    collaterals_value: str
    currency: list[str]
    failed_to_fetch: bool
    initial_margin: str
    is_under_liquidation: bool
    label: str
    maintenance_margin: str
    manager_id: int
    margin_type: str
    open_orders: list[Order]
    open_orders_margin: str
    positions: list[Position]
    positions_initial_margin: str
    positions_maintenance_margin: str
    positions_value: str
    projected_margin_change: str
    risk_universe_id: int
    subaccount_id: int
    subaccount_value: str
    vault_deposit_holds: list[VaultDepositHold]
    mm_credits: str | UnsetType = UNSET


class TransferPositionsDebugResponse(Struct):
    maker_result: TransferPositionsMakerDebugResponse
    taker_result: TransferPositionsTakerDebugResponse


class TransferPositionsResponse(Struct):
    maker_quote: Quote
    taker_quote: Quote


class Vault(Struct):
    curator: Address
    curator_shares: Decimal
    description: str
    name: str
    protocol: ProtocolVault
    whitelist_only: bool
    benchmark_price: Decimal | None | UnsetType = UNSET
    mtm_cap: Decimal | None | UnsetType = UNSET
    nav_benchmark: Decimal | None | UnsetType = UNSET
    nav_usd: Decimal | None | UnsetType = UNSET
    simulated_share_price_usd: Decimal | None | UnsetType = UNSET


class VaultCancelResponse(Struct):
    cancelled_request_ids: list[VaultRequestId]
    op_uuid: str
    operation_id: int


class VaultPerformanceHistoryResult(Struct):
    points: list[VaultPerformancePointResponse]
    resolution: PerformanceResolution
    subaccount_id: int


class VaultRequestAckResponse(Struct):
    request_id: VaultRequestId


class VaultRequestResponse(Struct):
    creation_timestamp_ms: int
    id: VaultRequestId
    signed_action: SignedAction
    subaccount_id: int
    user_action_hash: str
    wallet: Address


class VaultShareEntryResponse(Struct):
    shares: Decimal
    vault: Vault


class VaultSharesResponse(Struct):
    vaults: list[VaultShareEntryResponse]


class VaultsResponse(Struct):
    pagination: Pagination
    vaults: list[Vault]


class VolFeedDataResponse(Struct):
    confidence: str
    currency: str
    deadline: int
    expiry: int
    signatures: OracleSignatureDataResponse
    timestamp: int
    vol_data: VolSVIParamDataResponse


class WithdrawalForward(Struct):
    amount_forwarded: Decimal | None
    chain_id: int
    recipient: str
    status: WithdrawalForwardStatus
    destination_tx: str | None | UnsetType = UNSET
    forward_tx: str | None | UnsetType = UNSET
    hold_reason: str | None | UnsetType = UNSET
    message_id: str | None | UnsetType = UNSET
    rail: str | None | UnsetType = UNSET


class AggregatedOrdersResult(Struct):
    orders: list[Order]
    subaccount_id: int


class AggregatedTriggerOrdersResult(AggregatedOrdersResult):
    pass


class AssetEntry(Struct):
    address: str
    name: str
    universes: list[AssetUniverse]


class BatchOrderRequest(Struct):
    subaccount_id: int
    cancels: list[BatchCancelRequest] | UnsetType = UNSET
    orders: list[ReplaceOrderRequest] | UnsetType = UNSET


class BatchOrderResponse(Struct):
    cancels: list[BatchCancelResult]
    orders: list[BatchOrderResult]


class BlockProposalGetPublicResponse(Struct):
    proposals: list[BlockProposalResultPublic]


class BlockProposalGetResponse(Struct):
    proposals: list[BlockProposalPrivateResponse]


class Currency(Struct):
    currency: str
    managers: list[UniverseManagers]
    market_type: MarketType
    spot: list[SpotAssetEntry]
    spot_price: str
    option: AssetEntry | None | UnsetType = UNSET
    perp: AssetEntry | None | UnsetType = UNSET
    spot_price_24h: str | None | UnsetType = UNSET


class GetLatestSignedFeedsResponse(Struct):
    funding_data: dict[str, FundingFeedDataResponse]
    fwd_data: dict[str, dict[str, ForwardFeedDataResponse]]
    perp_data: dict[str, dict[str, PerpFeedDataResponse]]
    rate_data: dict[str, dict[str, RateFeedDataResponse]]
    spot_data: dict[str, SpotFeedDataResponse]
    vol_data: dict[str, dict[str, VolFeedDataResponse]]


class GetLiveIncidentsResponse(Struct):
    incidents: list[IncidentResponse]


class Instrument(Struct):
    amount_step: str
    base_asset_address: str
    base_asset_sub_id: str
    base_currency: str
    base_fee: str
    fifo_min_allocation: str
    instrument_name: str
    instrument_type: AssetType
    is_active: bool
    maker_fee_rate: str
    maximum_amount: str
    minimum_amount: str
    pro_rata_amount_step: str
    pro_rata_fraction: str
    quote_currency: str
    risk_universe_id: int
    scheduled_activation: int
    scheduled_deactivation: int
    taker_fee_rate: str
    tick_size: str
    erc20_details: SpotPublicDetails | None | UnsetType = UNSET
    mark_price_fee_rate_cap: str | None | UnsetType = UNSET
    option_details: OptionDetails | None | UnsetType = UNSET
    perp_details: PerpDetails | None | UnsetType = UNSET


class MultipleVaultRequestsResponse(Struct):
    requests: list[VaultRequestResponse]
    total: int


class WithdrawalEntry(Struct):
    amount: Decimal
    asset: str
    batch_status: BatchStatus
    batch_uuid: str
    erc20_address: str
    fee: Decimal
    operation_id: str
    recipient: str
    subaccount_id: int
    timestamp: int
    wallet: str
    forward: WithdrawalForward | None | UnsetType = UNSET
    tx_hash: str | None | UnsetType = UNSET


class WithdrawalHistoryResult(Struct):
    withdrawals: list[WithdrawalEntry]


class GetAllInstrumentsResponse(Struct):
    instruments: list[Instrument]
    pagination: Pagination
