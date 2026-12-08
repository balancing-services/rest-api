from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, TYPE_CHECKING, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset


from ..models.area import Area
from ..models.demand_basis import DemandBasis
from ..models.direction import Direction
from ..models.eic_code import EicCode
from ..models.reserve_type import ReserveType
import datetime

if TYPE_CHECKING:
    from ..models.balancing_capacity_demand import BalancingCapacityDemand


T = TypeVar("T", bound="BalancingCapacityDemands")


@_attrs_define
class BalancingCapacityDemands:
    """
    Attributes:
        area (Area): Area code
        eic_code (EicCode): Energy Identification Code (EIC)
        reserve_type (ReserveType): Reserve type
        direction (Direction): Balancing direction
        procured_at (datetime.datetime): Timestamp when the capacity was procured (allocation time or gate closure
            time).
            Used to distinguish different procurements (e.g., yearly vs hourly, or multiple procurement rounds).
             Example: 2024-08-15T14:30:00Z.
        demand_basis (DemandBasis): Whether the demand adds to the delivery period's total requirement (`additive`) or
            restates demand
            already represented by another procurement of the same period (`substitutive`), e.g. a re-run after
            a failed auction. When summing a period's total requirement across procurements, sum additive demand only.
        demands (list[BalancingCapacityDemand]):
        is_for_standard_product (bool | None | Unset): **Experimental** — may change or be removed without notice.

            Indicates if the capacity is procured for a European standard balancing energy product: a provider
            whose capacity bid wins must offer that energy on the standard product's platform (MARI for mFRR,
            PICASSO for aFRR). Set for procurements where capacity for multiple products is procured, telling their
            demands apart; may be null (or absent) otherwise. Absent and null are equivalent.
             Example: True.
    """

    area: Area
    eic_code: EicCode
    reserve_type: ReserveType
    direction: Direction
    procured_at: datetime.datetime
    demand_basis: DemandBasis
    demands: list[BalancingCapacityDemand]
    is_for_standard_product: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        area = self.area.value

        eic_code = self.eic_code.value

        reserve_type = self.reserve_type.value

        direction = self.direction.value

        procured_at = self.procured_at.isoformat()

        demand_basis = self.demand_basis.value

        demands = []
        for demands_item_data in self.demands:
            demands_item = demands_item_data.to_dict()
            demands.append(demands_item)

        is_for_standard_product: bool | None | Unset
        if isinstance(self.is_for_standard_product, Unset):
            is_for_standard_product = UNSET
        else:
            is_for_standard_product = self.is_for_standard_product

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "area": area,
                "eicCode": eic_code,
                "reserveType": reserve_type,
                "direction": direction,
                "procuredAt": procured_at,
                "demandBasis": demand_basis,
                "demands": demands,
            }
        )
        if is_for_standard_product is not UNSET:
            field_dict["isForStandardProduct"] = is_for_standard_product

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.balancing_capacity_demand import BalancingCapacityDemand

        d = dict(src_dict)
        area = Area(d.pop("area"))

        eic_code = EicCode(d.pop("eicCode"))

        reserve_type = ReserveType(d.pop("reserveType"))

        direction = Direction(d.pop("direction"))

        procured_at = datetime.datetime.fromisoformat(d.pop("procuredAt").replace("Z", "+00:00"))

        demand_basis = DemandBasis(d.pop("demandBasis"))

        demands = []
        _demands = d.pop("demands")
        for demands_item_data in _demands:
            demands_item = BalancingCapacityDemand.from_dict(demands_item_data)

            demands.append(demands_item)

        def _parse_is_for_standard_product(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_for_standard_product = _parse_is_for_standard_product(d.pop("isForStandardProduct", UNSET))

        balancing_capacity_demands = cls(
            area=area,
            eic_code=eic_code,
            reserve_type=reserve_type,
            direction=direction,
            procured_at=procured_at,
            demand_basis=demand_basis,
            demands=demands,
            is_for_standard_product=is_for_standard_product,
        )

        balancing_capacity_demands.additional_properties = d
        return balancing_capacity_demands

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
