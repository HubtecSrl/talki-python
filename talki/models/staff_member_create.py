from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.working_hours_slot import WorkingHoursSlot

from collections.abc import Sequence
from typing import Required, TypedDict

if TYPE_CHECKING:
    from ..models.working_hours_slot import WorkingHoursSlotDict


T = TypeVar("T", bound="StaffMemberCreate")


@_attrs_define
class StaffMemberCreate:
    """A new staff member at the location `location_id` names, the main location without it. They do only services of that
    location.

        Attributes:
            name (str): What the business and its callers call the member. Another member of the location with the same
                name, whatever its case, is refused with `staff_name_taken`.
            colour (None | str | Unset): A palette key: `rose`, `orange`, `amber`, `lime`, `teal`, `sky`, `indigo`,
                `violet`. Omit it for the first colour no other member of the location has.
            is_active (bool | Unset): False to add a member who takes no bookings yet. Default: True.
            sort_order (int | None | Unset): Position in the location's list. Omit it for the end of the list.
            working_hours (list[WorkingHoursSlot] | None | Unset): The member's own weekly hours. Omit it, or send null, for
                the location's hours. An empty list is refused: deactivate a member who does not work.
            service_ids (list[str] | Unset): Services of the same location the member does, from `GET /v1/services`. A
                service booked by nights or days (`booking_mode: day_range`) is refused.
    """

    name: str
    colour: None | str | Unset = UNSET
    is_active: bool | Unset = True
    sort_order: int | None | Unset = UNSET
    working_hours: list[WorkingHoursSlot] | None | Unset = UNSET
    service_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        colour: None | str | Unset
        if isinstance(self.colour, Unset):
            colour = UNSET
        else:
            colour = self.colour

        is_active = self.is_active

        sort_order: int | None | Unset
        if isinstance(self.sort_order, Unset):
            sort_order = UNSET
        else:
            sort_order = self.sort_order

        working_hours: list[dict[str, Any]] | None | Unset
        if isinstance(self.working_hours, Unset):
            working_hours = UNSET
        elif isinstance(self.working_hours, list):
            working_hours = []
            for working_hours_type_0_item_data in self.working_hours:
                working_hours_type_0_item = working_hours_type_0_item_data.to_dict()
                working_hours.append(working_hours_type_0_item)

        else:
            working_hours = self.working_hours

        service_ids: list[str] | Unset = UNSET
        if not isinstance(self.service_ids, Unset):
            service_ids = self.service_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if colour is not UNSET:
            field_dict["colour"] = colour
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order
        if working_hours is not UNSET:
            field_dict["working_hours"] = working_hours
        if service_ids is not UNSET:
            field_dict["service_ids"] = service_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.working_hours_slot import WorkingHoursSlot  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        def _parse_colour(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        colour = _parse_colour(d.pop("colour", UNSET))

        is_active = d.pop("is_active", UNSET)

        def _parse_sort_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sort_order = _parse_sort_order(d.pop("sort_order", UNSET))

        def _parse_working_hours(data: object) -> list[WorkingHoursSlot] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                working_hours_type_0 = []
                _working_hours_type_0 = data
                for working_hours_type_0_item_data in _working_hours_type_0:
                    working_hours_type_0_item = WorkingHoursSlot.from_dict(working_hours_type_0_item_data)

                    working_hours_type_0.append(working_hours_type_0_item)

                return working_hours_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WorkingHoursSlot] | None | Unset, data)

        working_hours = _parse_working_hours(d.pop("working_hours", UNSET))

        service_ids = cast(list[str], d.pop("service_ids", UNSET))

        staff_member_create = cls(
            name=name,
            colour=colour,
            is_active=is_active,
            sort_order=sort_order,
            working_hours=working_hours,
            service_ids=service_ids,
        )

        staff_member_create.additional_properties = d
        return staff_member_create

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


# `StaffMemberCreate` as a dict, which a method's `body=` takes in its place: a key
# left out is a field left out. A date, datetime or UUID can be its ISO string,
# an enum its value.
class StaffMemberCreateDict(TypedDict, total=False):
    name: Required[str]
    colour: str | None
    is_active: bool
    sort_order: int | None
    working_hours: Sequence[WorkingHoursSlotDict | WorkingHoursSlot] | None
    service_ids: Sequence[str]
