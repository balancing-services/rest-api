"""Tests for the optional isForStandardProduct flag on balancing capacity groups."""
from typing import Any

import pytest

from balancing_services.models.balancing_capacity_bids import BalancingCapacityBids
from balancing_services.models.balancing_capacity_demands import BalancingCapacityDemands
from balancing_services.models.balancing_capacity_prices import BalancingCapacityPrices
from balancing_services.models.balancing_capacity_volumes import BalancingCapacityVolumes
from balancing_services.types import UNSET

GROUP = {
    "area": "SK",
    "eicCode": "10YSK-SEPS-----K",
    "reserveType": "mFRR",
    "direction": "up",
}

MODELS: list[tuple[Any, dict[str, Any]]] = [
    (BalancingCapacityBids, {**GROUP, "currency": "EUR", "bids": []}),
    (BalancingCapacityPrices, {**GROUP, "currency": "EUR", "prices": []}),
    (BalancingCapacityVolumes, {**GROUP, "volumes": []}),
    (
        BalancingCapacityDemands,
        {**GROUP, "procuredAt": "2024-12-31T23:00:00Z", "demandBasis": "additive", "demands": []},
    ),
]


@pytest.mark.parametrize(("model", "base"), MODELS)
@pytest.mark.parametrize("value", [True, False, None])
def test_flag_round_trips(model: Any, base: dict[str, Any], value: bool | None) -> None:
    result = model.from_dict({**base, "isForStandardProduct": value})

    assert result.is_for_standard_product is value
    assert "isForStandardProduct" not in result.additional_properties
    assert result.to_dict()["isForStandardProduct"] is value


@pytest.mark.parametrize(("model", "base"), MODELS)
def test_flag_is_unset_when_absent(model: Any, base: dict[str, Any]) -> None:
    result = model.from_dict(base)

    assert result.is_for_standard_product is UNSET
    assert "isForStandardProduct" not in result.to_dict()
