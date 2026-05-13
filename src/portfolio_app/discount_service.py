"""Pure business rules — ideal for fast unit tests without HTTP."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from enum import StrEnum


class CustomerTier(StrEnum):
    BRONZE = "bronze"
    SILVER = "silver"
    GOLD = "gold"
    PLATINUM = "platinum"


@dataclass(frozen=True)
class CheckoutContext:
    """Inputs that affect discount calculation."""

    tier: CustomerTier
    subtotal_cents: int
    today: date


class DiscountError(ValueError):
    """Domain validation failure."""


def _tier_percent(tier: CustomerTier) -> int:
    return {
        CustomerTier.BRONZE: 0,
        CustomerTier.SILVER: 5,
        CustomerTier.GOLD: 12,
        CustomerTier.PLATINUM: 18,
    }[tier]


def preview_discount_cents(ctx: CheckoutContext) -> tuple[int, int]:
    """
    Return (discount_cents, percent_applied).

    Rules:
    - Percent comes from tier (bronze 0%, silver 5%, gold 12%).
    - December adds +2 percentage points (seasonal), capped at 20% total.
    - Subtotal must be non-negative; discount cannot exceed subtotal.
    """
    if ctx.subtotal_cents < 0:
        raise DiscountError("subtotal_cents must be non-negative")

    pct = _tier_percent(ctx.tier)
    if ctx.today.month == 12:
        pct = min(pct + 2, 20)

    raw = (ctx.subtotal_cents * pct) // 100
    discount = min(raw, ctx.subtotal_cents)
    return discount, pct
