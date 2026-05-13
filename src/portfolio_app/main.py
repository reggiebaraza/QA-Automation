"""FastAPI application — thin HTTP layer over domain logic."""

from __future__ import annotations

from datetime import date

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from portfolio_app import __version__
from portfolio_app.discount_service import (
    CheckoutContext,
    CustomerTier,
    DiscountError,
    preview_discount_cents,
)

app = FastAPI(
    title="QA Portfolio Demo API",
    description="Sample service for automated testing and CI/CD documentation.",
    version=__version__,
)


class HealthResponse(BaseModel):
    status: str = "ok"
    version: str


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(version=__version__)


class DiscountPreviewRequest(BaseModel):
    tier: CustomerTier
    subtotal_cents: int = Field(ge=0)
    today: date | None = None


class DiscountPreviewResponse(BaseModel):
    discount_cents: int
    percent_applied: int
    payable_cents: int


@app.post("/v1/checkout/discount-preview", response_model=DiscountPreviewResponse)
def discount_preview(body: DiscountPreviewRequest) -> DiscountPreviewResponse:
    ctx = CheckoutContext(
        tier=body.tier,
        subtotal_cents=body.subtotal_cents,
        today=body.today or date.today(),
    )
    try:
        discount, pct = preview_discount_cents(ctx)
    except DiscountError as e:
        raise HTTPException(status_code=422, detail=str(e)) from e
    payable = body.subtotal_cents - discount
    return DiscountPreviewResponse(
        discount_cents=discount,
        percent_applied=pct,
        payable_cents=payable,
    )
