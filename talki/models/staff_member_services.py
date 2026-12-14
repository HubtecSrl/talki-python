from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any, Required, TypedDict, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="StaffMemberServices")


@_attrs_define
class StaffMemberServices:
    """The whole set of services a staff member does, replacing the one they have. Bookings already made keep their member.

    Attributes:
        service_ids (list[str]): Every service the member does, from `GET /v1/services`; any other is unlinked. Services
            of the member's location only, and none booked by nights or days. An empty list unlinks them all.
    """

    service_ids: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        service_ids = self.service_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "service_ids": service_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_ids = cast(list[str], d.pop("service_ids"))

        staff_member_services = cls(
            service_ids=service_ids,
        )

        staff_member_services.additional_properties = d
        return staff_member_services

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


# `StaffMemberServices` as a dict, which a method's `body=` takes in its place: a key
# left out is a field left out. A date, datetime or UUID can be its ISO string,
# an enum its value.
class StaffMemberServicesDict(TypedDict, total=False):
    service_ids: Required[Sequence[str]]
