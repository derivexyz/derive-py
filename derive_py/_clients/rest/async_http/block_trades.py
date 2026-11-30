"""Block trade operations.

A block trade is a multi-leg trade two parties agree off the platform, directly
or through a broker; the exchange only settles it, at the prices both signed.
Each side is signed by its own party, with the payloads RFQ already uses: the
maker side as an RFQ quote, the taker side as an RFQ execution, over the same
priced legs. The taker's direction is the opposite of the maker's.

Two ways bring the sides together:

    broker      each party calls sign_side() and hands its side over; whoever
                holds both calls execute(), and may add a broker fee to each
                side up to that side's signed max_fee

    proposal    the maker calls send_proposal(); a taker who has the proposal
                calls accept_proposal(), which settles at once, with no broker fee

`subaccount_id` is always the subaccount signing or acting, so this module hangs
off Subaccount. Executed block trades are history: see `history.block_trades()`.

A session key needs the block_trade scope, which RFQ scopes do not cover, and an
RFQ trade scope for every instrument in the legs. Two subaccounts of one wallet
cannot trade a block with each other.
"""

from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING, Optional

from derive_py._clients.utils import sort_by_instrument_name, unset_if_none
from derive_py.data_types.generated_models import (
    AcceptBlockProposalRequest,
    BlockProposalGetPublicResponse,
    BlockProposalGetResponse,
    BlockProposalPrivateResponse,
    BlockProposalResultPublic,
    BlockTradeExecuteResponse,
    BlockTradeSideCheckResponse,
    CancelBlockProposalRequest,
    Direction,
    ExecuteBlockTradeRequest,
    GetBlockProposalsRequest,
    InvalidateBlockTradeSignatureRequest,
    LiquidityRole,
    PricedLegParamsAndResponse,
    PublicGetBlockProposalRequest,
    PublicGetBlockProposalsRequest,
    SendBlockProposalRequest,
    SignedBlockTradeSideRequest,
    SimulateBlockTradeRequest,
    VerifyBlockTradeRequest,
)

if TYPE_CHECKING:
    from .subaccount import Subaccount


class BlockTradeOperations:
    """Sign, propose, accept, check and settle block trades."""

    def __init__(self, *, subaccount: Subaccount):
        """
        Initialize block trade operations.

        Args:
            subaccount: Subaccount instance providing access to auth, config, and APIs
        """
        self._subaccount = subaccount

    def sign_side(
        self,
        *,
        role: LiquidityRole,
        direction: Direction,
        legs: list[PricedLegParamsAndResponse],
        max_fee: Decimal = Decimal("1000"),
        label: Optional[str] = None,
        signature_expiry_sec: Optional[int] = None,
        nonce: Optional[int] = None,
    ) -> SignedBlockTradeSideRequest:
        """Sign this subaccount's side of a block trade, without sending it.

        `direction` is this side's own: a taker signs the opposite of the maker.
        Every leg's instrument must be in the markets cache. The result is what
        execute() and verify() take; the broker fields it leaves unset
        (extra_fee, referral_code) are the submitter's to set, and are not signed.
        """

        legs = sort_by_instrument_name(legs)
        rfq = self._subaccount.rfq
        match role:
            case LiquidityRole.maker:
                signed_action = rfq._sign_quote(
                    direction=direction,
                    legs=legs,
                    max_fee=max_fee,
                    signature_expiry_sec=signature_expiry_sec,
                    nonce=nonce,
                )
            case LiquidityRole.taker:
                signed_action = rfq._sign_execution(
                    direction=direction,
                    legs=legs,
                    max_fee=max_fee,
                    signature_expiry_sec=signature_expiry_sec,
                    nonce=nonce,
                )

        return SignedBlockTradeSideRequest(
            direction=direction,
            legs=legs,
            max_fee=max_fee,
            nonce=str(signed_action.nonce),
            signature=signed_action.signature,
            signature_expiry_sec=signed_action.signature_expiry_sec,
            signer=signed_action.signer,
            subaccount_id=self._subaccount.id,
            label=unset_if_none(label),
        )

    async def execute(
        self,
        *,
        maker: SignedBlockTradeSideRequest,
        taker: SignedBlockTradeSideRequest,
    ) -> BlockTradeExecuteResponse:
        """Settle a block trade from both signed sides. The caller needs no access
        to either side's subaccount."""

        params = ExecuteBlockTradeRequest(maker_params=maker, taker_params=taker)
        result = await self._subaccount._private_api.rpc.execute_block_trade(params)
        return result

    async def verify(
        self,
        *,
        side: SignedBlockTradeSideRequest,
        role: LiquidityRole,
    ) -> BlockTradeSideCheckResponse:
        """Check a signed side of this subaccount as execute() would now: its
        signature, nonce and lifetime, its fee and margin, and the price band.
        Not enough margin is reported in the result, not raised."""

        params = VerifyBlockTradeRequest(
            role=role,
            direction=side.direction,
            legs=side.legs,
            max_fee=side.max_fee,
            nonce=side.nonce,
            signature=side.signature,
            signature_expiry_sec=side.signature_expiry_sec,
            signer=side.signer,
            subaccount_id=side.subaccount_id,
            client=side.client,
            extra_fee=side.extra_fee,
            label=side.label,
            referral_code=side.referral_code,
        )
        result = await self._subaccount._private_api.rpc.verify_block_trade(params)
        return result

    async def simulate(
        self,
        *,
        direction: Direction,
        legs: list[PricedLegParamsAndResponse],
        extra_fee: Optional[Decimal] = None,
    ) -> BlockTradeSideCheckResponse:
        """Estimate this subaccount's side before signing it: its fee, extra_fee
        included, its margin, and the price band."""

        params = SimulateBlockTradeRequest(
            direction=direction,
            legs=sort_by_instrument_name(legs),
            subaccount_id=self._subaccount.id,
            extra_fee=unset_if_none(extra_fee),
        )
        result = await self._subaccount._private_api.rpc.simulate_block_trade(params)
        return result

    async def send_proposal(
        self,
        *,
        direction: Direction,
        legs: list[PricedLegParamsAndResponse],
        max_fee: Decimal = Decimal("1000"),
        listed: Optional[bool] = None,
        recipient_wallet: Optional[str] = None,
        signature_expiry_sec: Optional[int] = None,
        nonce: Optional[int] = None,
    ) -> BlockProposalPrivateResponse:
        """Propose a block trade as its maker, signing this subaccount's side.

        With `recipient_wallet` only that wallet can see and accept it; with
        `listed` it is on the public list; with neither, anyone holding the
        proposal_id can. It stays open until shortly before
        `signature_expiry_sec`, and must stay open at least 60 seconds.
        """

        side = self.sign_side(
            role=LiquidityRole.maker,
            direction=direction,
            legs=legs,
            max_fee=max_fee,
            signature_expiry_sec=signature_expiry_sec,
            nonce=nonce,
        )
        params = SendBlockProposalRequest(
            direction=side.direction,
            legs=side.legs,
            max_fee=side.max_fee,
            nonce=side.nonce,
            signature=side.signature,
            signature_expiry_sec=side.signature_expiry_sec,
            signer=side.signer,
            subaccount_id=side.subaccount_id,
            listed=unset_if_none(listed),
            recipient_wallet=unset_if_none(recipient_wallet),
        )
        result = await self._subaccount._private_api.rpc.send_block_proposal(params)
        return result

    async def accept_proposal(
        self,
        *,
        proposal_id: str,
        max_fee: Decimal = Decimal("1000"),
        signature_expiry_sec: Optional[int] = None,
        nonce: Optional[int] = None,
    ) -> BlockProposalResultPublic:
        """Accept a proposal as its taker, settling the block trade at once.

        The request names only the proposal, so its legs and direction are
        fetched to sign this side over them, in the opposite direction.
        """

        proposal = await self.get_public_proposal(proposal_id=proposal_id)
        side = self.sign_side(
            role=LiquidityRole.taker,
            direction=Direction.sell if proposal.direction == Direction.buy else Direction.buy,
            legs=proposal.legs,
            max_fee=max_fee,
            signature_expiry_sec=signature_expiry_sec,
            nonce=nonce,
        )
        params = AcceptBlockProposalRequest(
            proposal_id=proposal_id,
            max_fee=side.max_fee,
            nonce=side.nonce,
            signature=side.signature,
            signature_expiry_sec=side.signature_expiry_sec,
            signer=side.signer,
            subaccount_id=side.subaccount_id,
        )
        result = await self._subaccount._private_api.rpc.accept_block_proposal(params)
        return result

    async def cancel_proposal(self, *, proposal_id: str) -> BlockProposalPrivateResponse:
        """End an open proposal: cancelled when this wallet made it, declined when
        it was sent to this wallet. An ended proposal can never execute."""

        params = CancelBlockProposalRequest(proposal_id=proposal_id, wallet=self._subaccount._auth.wallet)
        result = await self._subaccount._private_api.rpc.cancel_block_proposal(params)
        return result

    async def invalidate_signature(self, *, nonce: int) -> str:
        """Make a side this subaccount signed with `nonce` unusable, whoever holds
        it. Fails once that side has executed or is executing."""

        params = InvalidateBlockTradeSignatureRequest(nonce=str(nonce), subaccount_id=self._subaccount.id)
        result = await self._subaccount._private_api.rpc.invalidate_block_trade_signature(params)
        return result

    async def get_proposals(self) -> BlockProposalGetResponse:
        """Proposals this wallet made or was sent as recipient_wallet, open or
        recently ended, most recently updated first."""

        params = GetBlockProposalsRequest(wallet=self._subaccount._auth.wallet)
        result = await self._subaccount._private_api.rpc.get_block_proposals(params)
        return result

    async def get_public_proposal(self, *, proposal_id: str) -> BlockProposalResultPublic:
        """One proposal by id, as anyone holding the id may read it."""

        params = PublicGetBlockProposalRequest(proposal_id=proposal_id)
        result = await self._subaccount._public_api.rpc.get_block_proposal(params)
        return result

    async def get_public_proposals(self, *, currency: Optional[str] = None) -> BlockProposalGetPublicResponse:
        """The public list of listed proposals."""

        params = PublicGetBlockProposalsRequest(currency=unset_if_none(currency))
        result = await self._subaccount._public_api.rpc.get_block_proposals(params)
        return result
