from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="StaffTimeOff")


@_attrs_define
class StaffTimeOff:
    """A window one staff member is away: whole days, or an exact range. The member is not offered or assigned during it;
    bookings already inside it are not cancelled or moved.

        Attributes:
            id (str): Time off identifier.
            staff_member_id (str): The member who is away.
            all_day (bool): True for whole days, given by `start_date` and `end_date`. False for an exact range, given by
                `start_at` and `end_at`.
            start_date (None | str): First day, `YYYY-MM-DD`, when `all_day` is true. Null otherwise.
            end_date (None | str): Last day, included, `YYYY-MM-DD`, when `all_day` is true. Null otherwise.
            start_at (datetime.datetime): Start, RFC 3339 UTC. For whole days this is midnight at the start of `start_date`
                in the account's `timezone`.
            end_at (datetime.datetime): End, exclusive, RFC 3339 UTC. For whole days this is midnight at the end of
                `end_date`.
            note (None | str): The business's own note, such as "ferie". Never told to callers. Null when there is none.
            created_at (datetime.datetime): RFC 3339 UTC.
            updated_at (datetime.datetime): RFC 3339 UTC.
    """

    id: str
    staff_member_id: str
    all_day: bool
    start_date: None | str
    end_date: None | str
    start_at: datetime.datetime
    end_at: datetime.datetime
    note: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        staff_member_id = self.staff_member_id

        all_day = self.all_day

        start_date: None | str
        start_date = self.start_date

        end_date: None | str
        end_date = self.end_date

        start_at = self.start_at.isoformat()

        end_at = self.end_at.isoformat()

        note: None | str
        note = self.note

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "staff_member_id": staff_member_id,
                "all_day": all_day,
                "start_date": start_date,
                "end_date": end_date,
                "start_at": start_at,
                "end_at": end_at,
                "note": note,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        staff_member_id = d.pop("staff_member_id")

        all_day = d.pop("all_day")

        def _parse_start_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        start_date = _parse_start_date(d.pop("start_date"))

        def _parse_end_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_date = _parse_end_date(d.pop("end_date"))

        start_at = datetime.datetime.fromisoformat(d.pop("start_at"))

        end_at = datetime.datetime.fromisoformat(d.pop("end_at"))

        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        staff_time_off = cls(
            id=id,
            staff_member_id=staff_member_id,
            all_day=all_day,
            start_date=start_date,
            end_date=end_date,
            start_at=start_at,
            end_at=end_at,
            note=note,
            created_at=created_at,
            updated_at=updated_at,
        )

        staff_time_off.additional_properties = d
        return staff_time_off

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
