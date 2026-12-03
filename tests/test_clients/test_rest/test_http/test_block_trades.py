"""Tests for the block trade module.

Runs against live testnet, on the sync client only. Accepting a proposal or
executing a block trade needs a counterparty of a different wallet with margin,
and the shared test account cannot be its own counterparty, so those two paths
are not covered here.
"""

from decimal import Decimal

import pytest

from derive_py.data_types.generated_models import (
    BlockProposalGetPublicResponse,
    BlockProposalStatus,
    BlockTradeSideCheckResponse,
    Direction,
    LiquidityRole,
    PricedLegParamsAndResponse,
)

INSTRUMENT = "ETH-PERP"
# The venue's smallest block leg, as a multiple of the instrument's minimum amount.
BLOCK_MINIMUM_MULTIPLE = 100


def _legs(client) -> list[PricedLegParamsAndResponse]:
    """One leg of the smallest size a block trade takes, priced at mark."""

    instrument = client.markets.get_instrument(instrument_name=INSTRUMENT)
    mark = Decimal(client.markets.get_ticker(instrument_name=INSTRUMENT).mark_price)
    return [
        PricedLegParamsAndResponse(
            instrument_name=INSTRUMENT,
            direction=Direction.buy,
            amount=Decimal(instrument.minimum_amount) * BLOCK_MINIMUM_MULTIPLE,
            price=mark.quantize(Decimal(instrument.tick_size)),
        )
    ]


def test_block_trades_simulate(client_admin_wallet):
    result = client_admin_wallet.block_trades.simulate(direction=Direction.buy, legs=_legs(client_admin_wallet))
    assert isinstance(result, BlockTradeSideCheckResponse)


@pytest.mark.parametrize("role", [LiquidityRole.maker, LiquidityRole.taker])
def test_block_trades_signed_side_verifies(client_admin_wallet, role):
    """Each role signs a different RFQ payload; the exchange accepting the side
    is what shows the payload and module are the ones it expects."""

    block_trades = client_admin_wallet.block_trades
    side = block_trades.sign_side(role=role, direction=Direction.buy, legs=_legs(client_admin_wallet))
    result = block_trades.verify(side=side, role=role)
    assert result.is_valid, result.invalid_reason


def test_block_trades_proposal_lifecycle(client_admin_wallet):
    block_trades = client_admin_wallet.block_trades
    proposal = block_trades.send_proposal(direction=Direction.buy, legs=_legs(client_admin_wallet))
    try:
        assert proposal.status == BlockProposalStatus.open
        assert proposal.proposal_id in {p.proposal_id for p in block_trades.get_proposals().proposals}
        assert block_trades.get_public_proposal(proposal_id=proposal.proposal_id).proposal_id == proposal.proposal_id
    finally:
        cancelled = block_trades.cancel_proposal(proposal_id=proposal.proposal_id)
    assert cancelled.status == BlockProposalStatus.cancelled


def test_block_trades_public_proposals(client_admin_wallet):
    result = client_admin_wallet.block_trades.get_public_proposals()
    assert isinstance(result, BlockProposalGetPublicResponse)


def test_block_trades_invalidate_signature(client_admin_wallet):
    block_trades = client_admin_wallet.block_trades
    side = block_trades.sign_side(role=LiquidityRole.maker, direction=Direction.buy, legs=_legs(client_admin_wallet))
    assert block_trades.invalidate_signature(nonce=int(side.nonce)) == "ok"
