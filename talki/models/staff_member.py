from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.working_hours_slot import WorkingHoursSlot


T = TypeVar("T", bound="StaffMember")


@_attrs_define
class StaffMember:
    """One person of a location who takes bookings: the services they do, their weekly hours and their colour in the Talki
    calendar. A service some member does needs one of them free for each booking; a service no member does needs none. A
    change to the member, the services they do or their time off moves this member in the change feed. A deleted member
    leaves the feed silently: walk it again from the start to reconcile deletions.

        Attributes:
            id (str): Opaque Talki staff member identifier.
            location_id (str): The location the member works at (`GET /v1/locations`). They do services of that location
                only. Never null, and it never changes.
            name (str): What the business and its callers call the member, unique at the location whatever its case. The
                assistant says it when a caller asks for someone by name.
            colour (str): The member's colour in the Talki calendar, a palette key: `rose`, `orange`, `amber`, `lime`,
                `teal`, `sky`, `indigo`, `violet`. New keys may be added; treat an unknown one as no colour.
            is_active (bool): False for a member who takes no new bookings: never offered, never assigned, and refused when
                asked for by name. Their bookings stay.
            sort_order (int): The member's position in the location's list, lowest first.
            working_hours (list[WorkingHoursSlot] | None): The member's own weekly hours, or null when they work the
                location's hours (`GET /v1/working_hours`). They only narrow the location's: a time outside the location's
                hours, or in one of its closures, is never offered whatever these say.
            service_ids (list[str]): The services the member does, from `GET /v1/services`, oldest link first. A service no
                member does needs no member; one that some member does needs one of them free for each booking.
            created_at (datetime.datetime): RFC 3339 UTC.
            updated_at (datetime.datetime): RFC 3339 UTC. Moves when the member, the services they do or their time off
                changes.
    """

    id: str
    location_id: str
    name: str
    colour: str
    is_active: bool
    sort_order: int
    working_hours: list[WorkingHoursSlot] | None
    service_ids: list[str]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        location_id = self.location_id

        name = self.name

        colour = self.colour

        is_active = self.is_active

        sort_order = self.sort_order

        working_hours: list[dict[str, Any]] | None
        if isinstance(self.working_hours, list):
            working_hours = []
            for working_hours_type_0_item_data in self.working_hours:
                working_hours_type_0_item = working_hours_type_0_item_data.to_dict()
                working_hours.append(working_hours_type_0_item)

        else:
            working_hours = self.working_hours

        service_ids = self.service_ids

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "location_id": location_id,
                "name": name,
                "colour": colour,
                "is_active": is_active,
                "sort_order": sort_order,
                "working_hours": working_hours,
                "service_ids": service_ids,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.working_hours_slot import WorkingHoursSlot  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        location_id = d.pop("location_id")

        name = d.pop("name")

        colour = d.pop("colour")

        is_active = d.pop("is_active")

        sort_order = d.pop("sort_order")

        def _parse_working_hours(data: object) -> list[WorkingHoursSlot] | None:
            if data is None:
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
            return cast(list[WorkingHoursSlot] | None, data)

        working_hours = _parse_working_hours(d.pop("working_hours"))

        service_ids = cast(list[str], d.pop("service_ids"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        staff_member = cls(
            id=id,
            location_id=location_id,
            name=name,
            colour=colour,
            is_active=is_active,
            sort_order=sort_order,
            working_hours=working_hours,
            service_ids=service_ids,
            created_at=created_at,
            updated_at=updated_at,
        )

        staff_member.additional_properties = d
        return staff_member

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
