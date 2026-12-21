"""Order management operations."""

from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING, List, Optional

from derive_py._clients.utils import unset_if_none
from derive_py._web3.action_signing import SignedAction, TradeModuleData
from derive_py.config import INT64_MAX
from derive_py.data_types.generated_models import (
    BatchCancelRequest,
    BatchOrderRequest,
    BatchOrderResponse,
    CancelAllRequest,
    CancelByInstrumentRequest,
    CancelByInstrumentResponse,
    CancelByLabelRequest,
    CancelByLabelResponse,
    CancelByNonceRequest,
    CancelByNonceResponse,
    CancelOrderRequest,
    CreateOrderRequest,
    Direction,
    GetOpenOrdersRequest,
    GetOrderHistoryRequest,
    GetOrderRequest,
    Order,
    OrderCreatedResponse,
    OrderType,
    PaginatedOrdersResult,
    ReplaceOrderRequest,
    ReplaceOrderResponse,
    TimeInForce,
    TriggerPriceType,
    TriggerType,
)

if TYPE_CHECKING:
    from .subaccount import Subaccount


class OrderOperations:
    """High-level order management operations."""

    def __init__(self, subaccount: Subaccount):
        """
        Initialize order operations.

        Args:
            subaccount: Subaccount instance providing access to auth, config, and APIs
        """
        self._subaccount = subaccount

    async def create(
        self,
        *,
        amount: Decimal,
        direction: Direction,
        instrument_name: str,
        limit_price: Decimal,
        max_fee: Decimal = Decimal("1000"),
        nonce: Optional[int] = None,
        signature_expiry_sec: Optional[int] = None,
        extra_fee: Optional[Decimal] = None,
        is_atomic_signing: Optional[bool] = False,
        label: str = "",
        mmp: bool = False,
        order_type: OrderType = OrderType.limit,
        reduce_only: bool = False,
        reject_timestamp: int = INT64_MAX,
        time_in_force: TimeInForce = TimeInForce.gtc,
        trigger_price: Optional[Decimal] = None,
        trigger_price_type: Optional[TriggerPriceType] = None,
        trigger_type: Optional[TriggerType] = None,
    ) -> OrderCreatedResponse:
        """
        Create a new order.

        Amount and limit_price are automatically quantized to match instrument specifications.
        """

        subaccount_id = self._subaccount.id
        signed_action = self._sign_order(
            amount=amount,
            direction=direction,
            instrument_name=instrument_name,
            limit_price=limit_price,
            max_fee=max_fee,
            signature_expiry_sec=signature_expiry_sec,
            nonce=nonce,
        )

        params = CreateOrderRequest(
            amount=signed_action.module_data.amount,
            direction=direction,
            instrument_name=instrument_name,
            limit_price=signed_action.module_data.limit_price,
            max_fee=max_fee,
            nonce=str(signed_action.nonce),
            signature=signed_action.signature,
            signature_expiry_sec=signed_action.signature_expiry_sec,
            signer=signed_action.signer,
            subaccount_id=subaccount_id,
            extra_fee=unset_if_none(extra_fee),
            is_atomic_signing=unset_if_none(is_atomic_signing),
            label=label,
            mmp=mmp,
            order_type=order_type,
            reduce_only=reduce_only,
            reject_timestamp=reject_timestamp,
            time_in_force=time_in_force,
            trigger_price=unset_if_none(trigger_price),
            trigger_price_type=unset_if_none(trigger_price_type),
            trigger_type=unset_if_none(trigger_type),
        )
        result = await self._subaccount._private_api.rpc.order(params)
        return result

    async def get(self, *, order_id: str) -> Order:
        """Get state of an order by order id."""

        subaccount_id = self._subaccount.id
        params = GetOrderRequest(
            order_id=order_id,
            subaccount_id=subaccount_id,
        )
        result = await self._subaccount._private_api.rpc.get_order(params)
        return result

    async def history(
        self,
        *,
        from_timestamp: Optional[int] = None,
        to_timestamp: Optional[int] = None,
        page: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> PaginatedOrdersResult:
        """
        Get order history of the currently active subaccount.
        """

        params = GetOrderHistoryRequest(
            subaccount_id=self._subaccount.id,
            from_timestamp=unset_if_none(from_timestamp),
            to_timestamp=unset_if_none(to_timestamp),
            page=unset_if_none(page),
            page_size=unset_if_none(page_size),
        )
        result = await self._subaccount._private_api.rpc.get_order_history(params)
        return result

    async def list_open(self) -> List[Order]:
        """Get all open orders of a subaccount."""

        params = GetOpenOrdersRequest(subaccount_id=self._subaccount.id)
        result = await self._subaccount._private_api.rpc.get_open_orders(params)
        return result.orders

    async def cancel(
        self,
        *,
        instrument_name: str,
        order_id: str,
    ) -> Order:
        """
        Cancel a single order.
        """

        params = CancelOrderRequest(
            instrument_name=instrument_name,
            order_id=order_id,
            subaccount_id=self._subaccount.id,
        )
        result = await self._subaccount._private_api.rpc.cancel(params)
        return result

    async def cancel_by_label(
        self,
        *,
        label: str,
        instrument_name: Optional[str] = None,
    ) -> CancelByLabelResponse:
        """
        Cancel all open orders for a given subaccount and a given label.

        If instrument_name is provided, only orders for that instrument will be cancelled.

        v3 change: returns a cancelled-order count, not the cancelled orders.
        """

        params = CancelByLabelRequest(
            label=label,
            instrument_name=unset_if_none(instrument_name),
            subaccount_id=self._subaccount.id,
        )
        result = await self._subaccount._private_api.rpc.cancel_by_label(params)
        return result

    async def cancel_by_nonce(
        self,
        *,
        instrument_name: str,
        nonce: int,
    ) -> CancelByNonceResponse:
        """
        Cancel a single order by nonce. Uses up that nonce if the order does not exist,
        so any future orders with that nonce will fail.

        v3 change: CancelByNonceRequest no longer accepts wallet, dropped.
        """

        params = CancelByNonceRequest(
            nonce=str(nonce),
            instrument_name=instrument_name,
            subaccount_id=self._subaccount.id,
        )
        result = await self._subaccount._private_api.rpc.cancel_by_nonce(params)
        return result

    async def cancel_by_instrument(self, *, instrument_name: str) -> CancelByInstrumentResponse:
        """
        Cancel all orders for this instrument.

        v3 change: returns a cancelled-order count, not the cancelled orders.
        """

        params = CancelByInstrumentRequest(
            instrument_name=instrument_name,
            subaccount_id=self._subaccount.id,
        )
        result = await self._subaccount._private_api.rpc.cancel_by_instrument(params)
        return result

    async def cancel_all(self) -> str:
        """
        Cancel all orders for this instrument.

        v3 change: response is now the literal string "ok", not a Result object.
        """

        params = CancelAllRequest(subaccount_id=self._subaccount.id)
        result = await self._subaccount._private_api.rpc.cancel_all(params)
        return result

    async def replace(
        self,
        *,
        amount: Decimal,
        direction: Direction,
        instrument_name: str,
        limit_price: Decimal,
        max_fee: Decimal = Decimal("1000"),
        nonce: Optional[int] = None,
        signature_expiry_sec: Optional[int] = None,
        expected_filled_amount: Optional[Decimal] = None,
        extra_fee: Optional[Decimal] = None,
        is_atomic_signing: Optional[bool] = False,
        label: str = "",
        mmp: bool = False,
        nonce_to_cancel: Optional[int] = None,
        order_id_to_cancel: Optional[str] = None,
        order_type: OrderType = OrderType.limit,
        reduce_only: bool = False,
        reject_timestamp: int = INT64_MAX,
        time_in_force: TimeInForce = TimeInForce.gtc,
        trigger_price: Optional[Decimal] = None,
        trigger_price_type: Optional[TriggerPriceType] = None,
        trigger_type: Optional[TriggerType] = None,
    ) -> ReplaceOrderResponse:
        """
        Cancel an existing order with nonce or order_id and create new order with
        different order_id in a single RPC call.

        If the cancel fails, the new order will not be created.

        If the cancel succeeds but the new order fails, the old order will still be
        cancelled.

        Amount and limit_price are automatically quantized to match instrument specifications.

        v3 change: return shape is now ReplaceOrderResponse (cancelled_order,
        order | None, create_order_error | None), not a flat order. Check
        .create_order_error before assuming .order succeeded.
        """

        if (nonce_to_cancel is None) == (order_id_to_cancel is None):
            raise ValueError("Replace requires exactly one of nonce_to_cancel or order_id_to_cancel (but not both).")

        subaccount_id = self._subaccount.id
        signed_action = self._sign_order(
            amount=amount,
            direction=direction,
            instrument_name=instrument_name,
            limit_price=limit_price,
            max_fee=max_fee,
            signature_expiry_sec=signature_expiry_sec,
            nonce=nonce,
        )

        params = ReplaceOrderRequest(
            amount=signed_action.module_data.amount,
            direction=direction,
            instrument_name=instrument_name,
            limit_price=signed_action.module_data.limit_price,
            max_fee=max_fee,
            nonce=str(signed_action.nonce),
            signature=signed_action.signature,
            signature_expiry_sec=signed_action.signature_expiry_sec,
            signer=signed_action.signer,
            subaccount_id=subaccount_id,
            expected_filled_amount=unset_if_none(expected_filled_amount),
            extra_fee=unset_if_none(extra_fee),
            is_atomic_signing=unset_if_none(is_atomic_signing),
            label=label,
            mmp=mmp,
            nonce_to_cancel=unset_if_none(None if nonce_to_cancel is None else str(nonce_to_cancel)),
            order_id_to_cancel=unset_if_none(order_id_to_cancel),
            order_type=order_type,
            reduce_only=reduce_only,
            reject_timestamp=reject_timestamp,
            time_in_force=time_in_force,
            trigger_price=unset_if_none(trigger_price),
            trigger_price_type=unset_if_none(trigger_price_type),
            trigger_type=unset_if_none(trigger_type),
        )
        result = await self._subaccount._private_api.rpc.replace(params)
        return result

    def sign_batch_order(
        self,
        *,
        amount: Decimal,
        direction: Direction,
        instrument_name: str,
        limit_price: Decimal,
        max_fee: Decimal = Decimal("1000"),
        nonce: Optional[int] = None,
        signature_expiry_sec: Optional[int] = None,
        expected_filled_amount: Optional[Decimal] = None,
        extra_fee: Optional[Decimal] = None,
        label: str = "",
        mmp: bool = False,
        nonce_to_cancel: Optional[int] = None,
        order_id_to_cancel: Optional[str] = None,
        reject_post_only: Optional[bool] = None,
        reject_timestamp: int = INT64_MAX,
    ) -> ReplaceOrderRequest:
        """
        Sign one order of a batch without sending it: a post-only limit order, or a
        replace of an open order on the same instrument when nonce_to_cancel or
        order_id_to_cancel is set. The result is what batch() takes in `orders`.

        Amount and limit_price are quantized to the instrument, which must be in the
        markets cache.
        """

        if nonce_to_cancel is not None and order_id_to_cancel is not None:
            raise ValueError("A batch order replaces by at most one of nonce_to_cancel or order_id_to_cancel.")

        signed_action = self._sign_order(
            amount=amount,
            direction=direction,
            instrument_name=instrument_name,
            limit_price=limit_price,
            max_fee=max_fee,
            signature_expiry_sec=signature_expiry_sec,
            nonce=nonce,
        )

        return ReplaceOrderRequest(
            amount=signed_action.module_data.amount,
            direction=direction,
            instrument_name=instrument_name,
            limit_price=signed_action.module_data.limit_price,
            max_fee=max_fee,
            nonce=str(signed_action.nonce),
            signature=signed_action.signature,
            signature_expiry_sec=signed_action.signature_expiry_sec,
            signer=signed_action.signer,
            subaccount_id=self._subaccount.id,
            expected_filled_amount=unset_if_none(expected_filled_amount),
            extra_fee=unset_if_none(extra_fee),
            label=label,
            mmp=mmp,
            nonce_to_cancel=unset_if_none(None if nonce_to_cancel is None else str(nonce_to_cancel)),
            order_id_to_cancel=unset_if_none(order_id_to_cancel),
            order_type=OrderType.limit,
            reject_post_only=unset_if_none(reject_post_only),
            reject_timestamp=reject_timestamp,
            time_in_force=TimeInForce.post_only,
        )

    async def batch(
        self,
        *,
        orders: Optional[List[ReplaceOrderRequest]] = None,
        cancels: Optional[List[BatchCancelRequest]] = None,
    ) -> BatchOrderResponse:
        """
        Place, replace and cancel orders on this subaccount in one request.

        `orders` come from sign_batch_order(), all with the same signer; `cancels` name
        open orders by order_id and instrument_name. Together they hold 1 to 1000 items.
        The batch is checked as a whole, margin included: if a check fails, nothing is
        placed or cancelled. Past that, each order and cancel has its own result and
        status, and one can be rejected while the rest apply. Costs 50 matching
        rate-limit points whatever its size.
        """

        params = BatchOrderRequest(
            subaccount_id=self._subaccount.id,
            orders=unset_if_none(orders),
            cancels=unset_if_none(cancels),
        )
        result = await self._subaccount._private_api.rpc.batch_order(params)
        return result

    def _sign_order(
        self,
        *,
        amount: Decimal,
        direction: Direction,
        instrument_name: str,
        limit_price: Decimal,
        max_fee: Decimal,
        signature_expiry_sec: Optional[int],
        nonce: Optional[int],
    ) -> SignedAction[TradeModuleData]:
        """Sign a trade module order. The signed module data carries amount and
        limit_price quantized to the instrument, which is what the request must send."""

        instrument = self._subaccount.markets._get_cached_instrument(instrument_name=instrument_name)
        module_data = TradeModuleData(
            asset_address=instrument.base_asset_address,
            sub_id=int(instrument.base_asset_sub_id),
            limit_price=Decimal(limit_price).quantize(Decimal(instrument.tick_size)),
            amount=Decimal(amount).quantize(Decimal(instrument.amount_step)),
            max_fee=max_fee,
            recipient_id=self._subaccount.id,
            is_bid=direction == Direction.buy,
        )
        return self._subaccount.sign_action(
            nonce=nonce,
            module_address=self._subaccount._config.contracts.TRADE_MODULE,
            module_data=module_data,
            signature_expiry_sec=signature_expiry_sec,
        )
