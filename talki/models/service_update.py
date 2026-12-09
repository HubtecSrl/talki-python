from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypedDict, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceUpdate")


@_attrs_define
class ServiceUpdate:
    """The service fields you can change. Every field is optional; an omitted one is left unchanged. Everything else on a
    service — booking mode, stay rules, quantities, capacity — is read-only here.

        Attributes:
            name (str | Unset): What the business calls this service.
            description (None | str | Unset): Longer customer-facing description.
            price (None | str | Unset): Price as free text, the way the owner writes it, such as "25€", "from 25€" or "price
                on request". Stored as sent: not parsed, not validated as a number, and not a currency amount.
            duration_minutes (int | Unset): Length of one booking, in minutes. Rejected for a `day_range` service, whose
                length is measured in nights or days. Cannot be null: a service with no length is not bookable, and switching
                one off is `is_active: false`.
            is_active (bool | Unset): Switch the service off or on. An inactive service cannot be booked, by you or by the
                assistant, but still appears in `GET /v1/services` with `is_active: false`.
            min_notice_hours (int | Unset): Minimum booking notice, in hours (0 to 720; 0 removes it). See
                `Service.min_notice_hours`. Cannot be null.
            min_notice_next_open_day (bool | Unset): Never bookable for today, only from the next day the location is open.
                See `Service.min_notice_next_open_day`. Cannot be null.
    """

    name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    price: None | str | Unset = UNSET
    duration_minutes: int | Unset = UNSET
    is_active: bool | Unset = UNSET
    min_notice_hours: int | Unset = UNSET
    min_notice_next_open_day: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        price: None | str | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        duration_minutes = self.duration_minutes

        is_active = self.is_active

        min_notice_hours = self.min_notice_hours

        min_notice_next_open_day = self.min_notice_next_open_day

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if price is not UNSET:
            field_dict["price"] = price
        if duration_minutes is not UNSET:
            field_dict["duration_minutes"] = duration_minutes
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if min_notice_hours is not UNSET:
            field_dict["min_notice_hours"] = min_notice_hours
        if min_notice_next_open_day is not UNSET:
            field_dict["min_notice_next_open_day"] = min_notice_next_open_day

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price = _parse_price(d.pop("price", UNSET))

        duration_minutes = d.pop("duration_minutes", UNSET)

        is_active = d.pop("is_active", UNSET)

        min_notice_hours = d.pop("min_notice_hours", UNSET)

        min_notice_next_open_day = d.pop("min_notice_next_open_day", UNSET)

        service_update = cls(
            name=name,
            description=description,
            price=price,
            duration_minutes=duration_minutes,
            is_active=is_active,
            min_notice_hours=min_notice_hours,
            min_notice_next_open_day=min_notice_next_open_day,
        )

        service_update.additional_properties = d
        return service_update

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


# `ServiceUpdate` as a dict, which a method's `body=` takes in its place: a key
# left out is a field left out. A date, datetime or UUID can be its ISO string,
# an enum its value.
class ServiceUpdateDict(TypedDict, total=False):
    name: str
    description: str | None
    price: str | None
    duration_minutes: int
    is_active: bool
    min_notice_hours: int
    min_notice_next_open_day: bool
