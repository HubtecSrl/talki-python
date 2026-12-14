from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.working_hours_slot import WorkingHoursSlot

from collections.abc import Sequence
from typing import TypedDict

if TYPE_CHECKING:
    from ..models.working_hours_slot import WorkingHoursSlotDict


T = TypeVar("T", bound="StaffMemberUpdate")


@_attrs_define
class StaffMemberUpdate:
    """Changes to a staff member. Omitted fields stay unchanged. Bookings already made keep their member.

    Attributes:
        name (str | Unset): The member's new name, unique at the location. Cannot be null.
        colour (str | Unset): A palette key: `rose`, `orange`, `amber`, `lime`, `teal`, `sky`, `indigo`, `violet`.
            Cannot be null.
        is_active (bool | Unset): False to stop new bookings with the member; their bookings stay. Cannot be null.
        sort_order (int | Unset): Position in the location's list. Cannot be null.
        working_hours (list[WorkingHoursSlot] | None | Unset): The member's whole week, replacing their hours. Send null
            to go back to the location's hours. An empty list is refused.
    """

    name: str | Unset = UNSET
    colour: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    sort_order: int | Unset = UNSET
    working_hours: list[WorkingHoursSlot] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        colour = self.colour

        is_active = self.is_active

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if colour is not UNSET:
            field_dict["colour"] = colour
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order
        if working_hours is not UNSET:
            field_dict["working_hours"] = working_hours

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.working_hours_slot import WorkingHoursSlot  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        colour = d.pop("colour", UNSET)

        is_active = d.pop("is_active", UNSET)

        sort_order = d.pop("sort_order", UNSET)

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

        staff_member_update = cls(
            name=name,
            colour=colour,
            is_active=is_active,
            sort_order=sort_order,
            working_hours=working_hours,
        )

        staff_member_update.additional_properties = d
        return staff_member_update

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


# `StaffMemberUpdate` as a dict, which a method's `body=` takes in its place: a key
# left out is a field left out. A date, datetime or UUID can be its ISO string,
# an enum its value.
class StaffMemberUpdateDict(TypedDict, total=False):
    name: str
    colour: str
    is_active: bool
    sort_order: int
    working_hours: Sequence[WorkingHoursSlotDict | WorkingHoursSlot] | None
