"""API tests: HTTP contract + validation against the ASGI app."""

from datetime import date

import pytest

from portfolio_app.discount_service import DiscountError


@pytest.mark.api
def test_health(api_client) -> None:
    r = api_client.get("/health")
    assert r.status_code == 200
    data = r.json()
    assert data["status"] == "ok"
    assert "version" in data


@pytest.mark.api
def test_discount_preview_happy_path(api_client) -> None:
    payload = {
        "tier": "silver",
        "subtotal_cents": 2000,
        "today": "2026-07-01",
    }
    r = api_client.post("/v1/checkout/discount-preview", json=payload)
    assert r.status_code == 200
    body = r.json()
    assert body["percent_applied"] == 5
    assert body["discount_cents"] == 100
    assert body["payable_cents"] == 1900


@pytest.mark.api
def test_discount_preview_defaults_today(api_client, monkeypatch) -> None:
    fixed = date(2026, 12, 10)

    class _FakeDate(date):
        @classmethod
        def today(cls) -> date:  # noqa: N805
            return fixed

    monkeypatch.setattr("portfolio_app.main.date", _FakeDate)

    r = api_client.post(
        "/v1/checkout/discount-preview",
        json={"tier": "platinum", "subtotal_cents": 1000},
    )
    assert r.status_code == 200
    assert r.json()["percent_applied"] == 20


@pytest.mark.api
def test_invalid_tier_returns_validation_error(api_client) -> None:
    r = api_client.post(
        "/v1/checkout/discount-preview",
        json={"tier": "diamond", "subtotal_cents": 100},
    )
    assert r.status_code == 422


@pytest.mark.api
def test_negative_subtotal_rejected_by_schema(api_client) -> None:
    r = api_client.post(
        "/v1/checkout/discount-preview",
        json={"tier": "bronze", "subtotal_cents": -5},
    )
    assert r.status_code == 422


@pytest.mark.api
def test_domain_error_maps_to_422(api_client, monkeypatch) -> None:
    import portfolio_app.main as main_mod

    def _raise(*_a, **_kw):
        raise DiscountError("simulated domain failure")

    monkeypatch.setattr(main_mod, "preview_discount_cents", _raise)
    r = api_client.post(
        "/v1/checkout/discount-preview",
        json={"tier": "bronze", "subtotal_cents": 100},
    )
    assert r.status_code == 422
    assert "simulated" in r.json()["detail"]
