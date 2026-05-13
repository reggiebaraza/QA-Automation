"""Unit tests: domain logic only (no HTTP)."""

from datetime import date

import pytest

from portfolio_app.discount_service import (
    CheckoutContext,
    CustomerTier,
    DiscountError,
    preview_discount_cents,
)


@pytest.mark.unit
def test_bronze_no_discount_outside_december() -> None:
    ctx = CheckoutContext(
        tier=CustomerTier.BRONZE,
        subtotal_cents=10_000,
        today=date(2026, 6, 1),
    )
    discount, pct = preview_discount_cents(ctx)
    assert pct == 0
    assert discount == 0


@pytest.mark.unit
def test_silver_five_percent() -> None:
    ctx = CheckoutContext(
        tier=CustomerTier.SILVER,
        subtotal_cents=1000,
        today=date(2026, 3, 15),
    )
    discount, pct = preview_discount_cents(ctx)
    assert pct == 5
    assert discount == 50


@pytest.mark.unit
def test_gold_twelve_percent() -> None:
    ctx = CheckoutContext(
        tier=CustomerTier.GOLD,
        subtotal_cents=10_000,
        today=date(2026, 1, 2),
    )
    discount, pct = preview_discount_cents(ctx)
    assert pct == 12
    assert discount == 1200


@pytest.mark.unit
def test_december_adds_two_points_capped_at_twenty() -> None:
    # 18% (platinum) + 2 seasonal = 20% cap
    ctx = CheckoutContext(
        tier=CustomerTier.PLATINUM,
        subtotal_cents=100_000,
        today=date(2026, 12, 1),
    )
    discount, pct = preview_discount_cents(ctx)
    assert pct == 20
    assert discount == 20_000


@pytest.mark.unit
def test_discount_never_exceeds_subtotal() -> None:
    ctx = CheckoutContext(
        tier=CustomerTier.SILVER,
        subtotal_cents=0,
        today=date(2026, 6, 1),
    )
    discount, pct = preview_discount_cents(ctx)
    assert discount == 0
    assert pct == 5


@pytest.mark.unit
def test_negative_subtotal_raises() -> None:
    ctx = CheckoutContext(
        tier=CustomerTier.BRONZE,
        subtotal_cents=-1,
        today=date(2026, 6, 1),
    )
    with pytest.raises(DiscountError):
        preview_discount_cents(ctx)
