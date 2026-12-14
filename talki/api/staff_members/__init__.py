"""The `staff_members` operations, one module each, and `StaffMembersResource` / `AsyncStaffMembersResource`,
which `Talki` and `AsyncTalki` expose as `staff_members`."""

import datetime
from functools import cached_property

from ... import _resource
from ... import pagination as _pagination
from ...models.staff_member import StaffMember
from ...models.staff_member_create import StaffMemberCreate, StaffMemberCreateDict
from ...models.staff_member_list import StaffMemberList
from ...models.staff_member_services import StaffMemberServices, StaffMemberServicesDict
from ...models.staff_member_update import StaffMemberUpdate, StaffMemberUpdateDict
from ...models.staff_time_off import StaffTimeOff
from ...models.staff_time_off_create import StaffTimeOffCreate, StaffTimeOffCreateDict
from ...models.staff_time_off_list import StaffTimeOffList
from ...models.staff_time_off_update import StaffTimeOffUpdate, StaffTimeOffUpdateDict
from ...types import UNSET, Unset
from . import (
    create_staff_member,
    create_staff_member_time_off,
    delete_staff_member,
    delete_staff_member_time_off,
    get_staff_member,
    list_staff_member_time_off,
    list_staff_members,
    replace_staff_member_services,
    update_staff_member,
    update_staff_member_time_off,
)

__all__ = [
    "AsyncStaffMembersResource",
    "AsyncStaffMembersResourceWithRawResponse",
    "StaffMembersResource",
    "StaffMembersResourceWithRawResponse",
]


class StaffMembersResourceWithRawResponse(_resource.Resource):
    """`talki.staff_members.with_raw_response`: the methods of `talki.staff_members`, each
    returning the whole answer, a `talki.RawResponse` whose `parse()` is what the
    method returns. An error raises as it does there."""

    def create(
        self,
        *,
        body: StaffMemberCreate | StaffMemberCreateDict,
        location_id: None | str | Unset = UNSET,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffMember]:
        """`talki.staff_members.create`, returning the whole answer."""
        body = _resource.as_body(body, StaffMemberCreate)
        return _resource.raw(
            create_staff_member.sync_detailed(
                client=self._client,
                body=body,
                location_id=location_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    def create_time_off(
        self,
        staff_member_id: str,
        *,
        body: StaffTimeOffCreate | StaffTimeOffCreateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffTimeOff]:
        """`talki.staff_members.create_time_off`, returning the whole answer."""
        body = _resource.as_body(body, StaffTimeOffCreate)
        return _resource.raw(
            create_staff_member_time_off.sync_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    def delete(
        self,
        staff_member_id: str,
        *,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[None]:
        """`talki.staff_members.delete`, returning the whole answer."""
        return _resource.raw(
            delete_staff_member.sync_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    def delete_time_off(
        self,
        staff_member_id: str,
        time_off_id: str,
        *,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[None]:
        """`talki.staff_members.delete_time_off`, returning the whole answer."""
        return _resource.raw(
            delete_staff_member_time_off.sync_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                time_off_id=time_off_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    def get(
        self,
        staff_member_id: str,
        *,
        talki_version: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffMember]:
        """`talki.staff_members.get`, returning the whole answer."""
        return _resource.raw(
            get_staff_member.sync_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                talki_version=talki_version,
            )
        )

    def list_time_off(
        self,
        staff_member_id: str,
        *,
        from_: datetime.date | None | Unset = UNSET,
        to: datetime.date | None | Unset = UNSET,
        talki_version: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffTimeOffList]:
        """`talki.staff_members.list_time_off`, returning the whole answer."""
        return _resource.raw(
            list_staff_member_time_off.sync_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                from_=from_,
                to=to,
                talki_version=talki_version,
            )
        )

    def replace_services(
        self,
        staff_member_id: str,
        *,
        body: StaffMemberServices | StaffMemberServicesDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffMember]:
        """`talki.staff_members.replace_services`, returning the whole answer."""
        body = _resource.as_body(body, StaffMemberServices)
        return _resource.raw(
            replace_staff_member_services.sync_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    def update(
        self,
        staff_member_id: str,
        *,
        body: StaffMemberUpdate | StaffMemberUpdateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffMember]:
        """`talki.staff_members.update`, returning the whole answer."""
        body = _resource.as_body(body, StaffMemberUpdate)
        return _resource.raw(
            update_staff_member.sync_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    def update_time_off(
        self,
        staff_member_id: str,
        time_off_id: str,
        *,
        body: StaffTimeOffUpdate | StaffTimeOffUpdateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffTimeOff]:
        """`talki.staff_members.update_time_off`, returning the whole answer."""
        body = _resource.as_body(body, StaffTimeOffUpdate)
        return _resource.raw(
            update_staff_member_time_off.sync_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                time_off_id=time_off_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    def list(
        self,
        *,
        limit: int | Unset = 50,
        cursor: None | str | Unset = UNSET,
        location_id: None | str | Unset = UNSET,
        talki_version: str | Unset = UNSET,
    ) -> _resource.RawResponse[_pagination.Page[StaffMember]]:
        """`talki.staff_members.list`, returning the whole answer."""

        def fetch(cursor: None | str | Unset) -> StaffMemberList:
            return _resource.unwrap(
                list_staff_members.sync_detailed(
                    client=self._client,
                    limit=limit,
                    cursor=cursor,
                    location_id=location_id,
                    talki_version=talki_version,
                )
            )

        return _resource.raw(
            list_staff_members.sync_detailed(
                client=self._client,
                limit=limit,
                cursor=cursor,
                location_id=location_id,
                talki_version=talki_version,
            )
        ).map(lambda page: _pagination.Page(page, fetch, cursor))


class StaffMembersResource(_resource.Resource):
    """`talki.staff_members`: each method sends one operation and returns its value, or
    raises the `talki.ApiError` subclass for its error."""

    @cached_property
    def with_raw_response(self) -> StaffMembersResourceWithRawResponse:
        """The same methods, each returning the whole answer: its status and
        headers (`ETag`, `X-Request-Id`, the rate limits) with the value."""
        return StaffMembersResourceWithRawResponse(self._client)

    def create(
        self,
        *,
        body: StaffMemberCreate | StaffMemberCreateDict,
        location_id: None | str | Unset = UNSET,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> StaffMember:
        """Create a staff member

         Add a staff member at the location `location_id` names, the main location without it, optionally
        with the services of that location they do. Requires `Idempotency-Key`. Requires `staff:write`.
        Limited to 120 requests per minute per account (API key) or per installation (OAuth), and to 20
        creations per minute shared by the services, resources, staff members, tags, caller rules and
        WhatsApp contact rules you create.

        Args:
            location_id (None | str | Unset): The location the member works at, an id from `GET
                /v1/locations` (inactive ones included). Omit it for the main location.
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset): Required by this operation. Omitted, the request is refused
                unless the client adds one, as `Talki` and `AsyncTalki` do unless built with
                `auto_idempotency=False`.
            body (StaffMemberCreate | StaffMemberCreateDict): A new staff member at the location `location_id` names, the main
                location without it. They do only services of that location.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffMember
        """
        return (
            self.with_raw_response.create(
                body=body,
                location_id=location_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    def create_time_off(
        self,
        staff_member_id: str,
        *,
        body: StaffTimeOffCreate | StaffTimeOffCreateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> StaffTimeOff:
        """Create time off

         Add whole days or an exact range during which the member is not offered or assigned. Bookings
        already inside it are not cancelled or moved. Requires `Idempotency-Key`. Requires `staff:write`.
        Limited to 120 requests per minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset): Required by this operation. Omitted, the request is refused
                unless the client adds one, as `Talki` and `AsyncTalki` do unless built with
                `auto_idempotency=False`.
            body (StaffTimeOffCreate | StaffTimeOffCreateDict): New time off for one staff member: `all_day: true` with
                `start_date` and `end_date`, or an exact range with `start_at` and `end_at`.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffTimeOff
        """
        return (
            self.with_raw_response.create_time_off(
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    def delete(
        self,
        staff_member_id: str,
        *,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> None:
        """Delete a staff member

         Delete a staff member for good, with the services they do and their time off. Refused with
        `staff_member_has_upcoming_bookings` while any of their bookings is still to come or under way: set
        `is_active: false` instead, which stops new bookings with them and keeps those. Past and cancelled
        bookings stay, with `staff_member_id` null. Requires `staff:write`. Limited to 120 requests per
        minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset):

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            None
        """
        (
            self.with_raw_response.delete(
                staff_member_id=staff_member_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    def delete_time_off(
        self,
        staff_member_id: str,
        time_off_id: str,
        *,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> None:
        """Delete time off

         Remove time off. The member can be offered and assigned in that time again. Requires `staff:write`.
        Limited to 120 requests per minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            time_off_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset):

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            None
        """
        (
            self.with_raw_response.delete_time_off(
                staff_member_id=staff_member_id,
                time_off_id=time_off_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    def get(
        self,
        staff_member_id: str,
        *,
        talki_version: str | Unset = UNSET,
    ) -> StaffMember:
        """Retrieve a staff member

         Return one staff member belonging to the account, with the services they do. Requires `staff:read`.
        Limited to 600 requests per minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffMember
        """
        return (
            self.with_raw_response.get(
                staff_member_id=staff_member_id,
                talki_version=talki_version,
            )
        ).parse()

    def list_time_off(
        self,
        staff_member_id: str,
        *,
        from_: datetime.date | None | Unset = UNSET,
        to: datetime.date | None | Unset = UNSET,
        talki_version: str | Unset = UNSET,
    ) -> StaffTimeOffList:
        """List a staff member's time off

         Return the member's time off overlapping a range of local days, earliest first, in one page.
        Requires `staff:read`. Limited to 600 requests per minute per account (API key) or per installation
        (OAuth).

        Args:
            staff_member_id (str):
            from_ (datetime.date | None | Unset): First day to list, `YYYY-MM-DD`. Defaults to today.
            to (datetime.date | None | Unset): Last day to list, included, `YYYY-MM-DD`. Defaults to a
                year after `from`. At most 366 days after `from`.
            talki_version (str | Unset):  Example: 2026-10-01.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffTimeOffList
        """
        return (
            self.with_raw_response.list_time_off(
                staff_member_id=staff_member_id,
                from_=from_,
                to=to,
                talki_version=talki_version,
            )
        ).parse()

    def replace_services(
        self,
        staff_member_id: str,
        *,
        body: StaffMemberServices | StaffMemberServicesDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> StaffMember:
        """Replace a staff member's services

         Replace the whole set of services a staff member does with services of their location. Bookings
        already made keep their member. Requires `staff:write`. Limited to 120 requests per minute per
        account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset):
            body (StaffMemberServices | StaffMemberServicesDict): The whole set of services a staff member does, replacing the
                one they have. Bookings already made keep their member.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffMember
        """
        return (
            self.with_raw_response.replace_services(
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    def update(
        self,
        staff_member_id: str,
        *,
        body: StaffMemberUpdate | StaffMemberUpdateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> StaffMember:
        """Update a staff member

         Change a staff member's name, colour, active state, position or weekly hours; omitted fields stay
        unchanged. Bookings already made keep their member. Requires `staff:write`. Limited to 120 requests
        per minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset):
            body (StaffMemberUpdate | StaffMemberUpdateDict): Changes to a staff member. Omitted fields stay unchanged.
                Bookings already made keep their member.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffMember
        """
        return (
            self.with_raw_response.update(
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    def update_time_off(
        self,
        staff_member_id: str,
        time_off_id: str,
        *,
        body: StaffTimeOffUpdate | StaffTimeOffUpdateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> StaffTimeOff:
        """Update time off

         Change time off; omitted fields stay unchanged. To move it, send the whole new window. Requires
        `staff:write`. Limited to 120 requests per minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            time_off_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset):
            body (StaffTimeOffUpdate | StaffTimeOffUpdateDict): A partial edit of time off. To move it, send the whole new
                window; changing `all_day` also needs it.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffTimeOff
        """
        return (
            self.with_raw_response.update_time_off(
                staff_member_id=staff_member_id,
                time_off_id=time_off_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    def list(
        self,
        *,
        limit: int | Unset = 50,
        cursor: None | str | Unset = UNSET,
        location_id: None | str | Unset = UNSET,
        talki_version: str | Unset = UNSET,
    ) -> _pagination.Page[StaffMember]:
        """List staff member changes

         Walk the staff member change feed in commit order. A member moves when the services they do or their
        time off change too. Walking from no cursor until `has_more` is false reads every current member,
        active or not. Requires `staff:read`. Limited to 600 requests per minute per account (API key) or
        per installation (OAuth).

        Args:
            limit (int | Unset): Maximum number of staff members to return. Default: 50.
            cursor (None | str | Unset): Opaque position in the change feed, from a previous
                response's `next_cursor`. Omit to start from the beginning. Store the last one you
                received: it is how you resume a sync without re-reading every member. Not interchangeable
                with another endpoint's cursor.
            location_id (None | str | Unset): Only the records of this location, an id from `GET
                /v1/locations` (inactive ones included). Omit for every location: each record carries its
                `location_id`. Allowed on the change feed, because a record never changes location; a
                cursor is then bound to the location it was issued for, and refused with `invalid_cursor`
                under another `location_id` or without one.
            talki_version (str | Unset):  Example: 2026-10-01.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            Page[StaffMember]: This page. Iterating it yields every row from here on,
            fetching the pages after it as it goes.
        """
        return (
            self.with_raw_response.list(
                limit=limit,
                cursor=cursor,
                location_id=location_id,
                talki_version=talki_version,
            )
        ).parse()


class AsyncStaffMembersResourceWithRawResponse(_resource.Resource):
    """`talki.staff_members.with_raw_response` on `AsyncTalki`: the methods of `talki.staff_members`, each
    returning the whole answer, a `talki.RawResponse` whose `parse()` is what the
    method returns. An error raises as it does there."""

    async def create(
        self,
        *,
        body: StaffMemberCreate | StaffMemberCreateDict,
        location_id: None | str | Unset = UNSET,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffMember]:
        """`talki.staff_members.create`, returning the whole answer."""
        body = _resource.as_body(body, StaffMemberCreate)
        return _resource.raw(
            await create_staff_member.asyncio_detailed(
                client=self._client,
                body=body,
                location_id=location_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    async def create_time_off(
        self,
        staff_member_id: str,
        *,
        body: StaffTimeOffCreate | StaffTimeOffCreateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffTimeOff]:
        """`talki.staff_members.create_time_off`, returning the whole answer."""
        body = _resource.as_body(body, StaffTimeOffCreate)
        return _resource.raw(
            await create_staff_member_time_off.asyncio_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    async def delete(
        self,
        staff_member_id: str,
        *,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[None]:
        """`talki.staff_members.delete`, returning the whole answer."""
        return _resource.raw(
            await delete_staff_member.asyncio_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    async def delete_time_off(
        self,
        staff_member_id: str,
        time_off_id: str,
        *,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[None]:
        """`talki.staff_members.delete_time_off`, returning the whole answer."""
        return _resource.raw(
            await delete_staff_member_time_off.asyncio_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                time_off_id=time_off_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    async def get(
        self,
        staff_member_id: str,
        *,
        talki_version: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffMember]:
        """`talki.staff_members.get`, returning the whole answer."""
        return _resource.raw(
            await get_staff_member.asyncio_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                talki_version=talki_version,
            )
        )

    async def list_time_off(
        self,
        staff_member_id: str,
        *,
        from_: datetime.date | None | Unset = UNSET,
        to: datetime.date | None | Unset = UNSET,
        talki_version: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffTimeOffList]:
        """`talki.staff_members.list_time_off`, returning the whole answer."""
        return _resource.raw(
            await list_staff_member_time_off.asyncio_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                from_=from_,
                to=to,
                talki_version=talki_version,
            )
        )

    async def replace_services(
        self,
        staff_member_id: str,
        *,
        body: StaffMemberServices | StaffMemberServicesDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffMember]:
        """`talki.staff_members.replace_services`, returning the whole answer."""
        body = _resource.as_body(body, StaffMemberServices)
        return _resource.raw(
            await replace_staff_member_services.asyncio_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    async def update(
        self,
        staff_member_id: str,
        *,
        body: StaffMemberUpdate | StaffMemberUpdateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffMember]:
        """`talki.staff_members.update`, returning the whole answer."""
        body = _resource.as_body(body, StaffMemberUpdate)
        return _resource.raw(
            await update_staff_member.asyncio_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    async def update_time_off(
        self,
        staff_member_id: str,
        time_off_id: str,
        *,
        body: StaffTimeOffUpdate | StaffTimeOffUpdateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> _resource.RawResponse[StaffTimeOff]:
        """`talki.staff_members.update_time_off`, returning the whole answer."""
        body = _resource.as_body(body, StaffTimeOffUpdate)
        return _resource.raw(
            await update_staff_member_time_off.asyncio_detailed(
                client=self._client,
                staff_member_id=staff_member_id,
                time_off_id=time_off_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        )

    async def list(
        self,
        *,
        limit: int | Unset = 50,
        cursor: None | str | Unset = UNSET,
        location_id: None | str | Unset = UNSET,
        talki_version: str | Unset = UNSET,
    ) -> _resource.RawResponse[_pagination.AsyncPage[StaffMember]]:
        """`talki.staff_members.list`, returning the whole answer."""

        async def fetch(cursor: None | str | Unset) -> StaffMemberList:
            return _resource.unwrap(
                await list_staff_members.asyncio_detailed(
                    client=self._client,
                    limit=limit,
                    cursor=cursor,
                    location_id=location_id,
                    talki_version=talki_version,
                )
            )

        return _resource.raw(
            await list_staff_members.asyncio_detailed(
                client=self._client,
                limit=limit,
                cursor=cursor,
                location_id=location_id,
                talki_version=talki_version,
            )
        ).map(lambda page: _pagination.AsyncPage(page, fetch, cursor))


class AsyncStaffMembersResource(_resource.Resource):
    """`talki.staff_members` on `AsyncTalki`: each method sends one operation and returns its value, or
    raises the `talki.ApiError` subclass for its error."""

    @cached_property
    def with_raw_response(self) -> AsyncStaffMembersResourceWithRawResponse:
        """The same methods, each returning the whole answer: its status and
        headers (`ETag`, `X-Request-Id`, the rate limits) with the value."""
        return AsyncStaffMembersResourceWithRawResponse(self._client)

    async def create(
        self,
        *,
        body: StaffMemberCreate | StaffMemberCreateDict,
        location_id: None | str | Unset = UNSET,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> StaffMember:
        """Create a staff member

         Add a staff member at the location `location_id` names, the main location without it, optionally
        with the services of that location they do. Requires `Idempotency-Key`. Requires `staff:write`.
        Limited to 120 requests per minute per account (API key) or per installation (OAuth), and to 20
        creations per minute shared by the services, resources, staff members, tags, caller rules and
        WhatsApp contact rules you create.

        Args:
            location_id (None | str | Unset): The location the member works at, an id from `GET
                /v1/locations` (inactive ones included). Omit it for the main location.
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset): Required by this operation. Omitted, the request is refused
                unless the client adds one, as `Talki` and `AsyncTalki` do unless built with
                `auto_idempotency=False`.
            body (StaffMemberCreate | StaffMemberCreateDict): A new staff member at the location `location_id` names, the main
                location without it. They do only services of that location.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffMember
        """
        return (
            await self.with_raw_response.create(
                body=body,
                location_id=location_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    async def create_time_off(
        self,
        staff_member_id: str,
        *,
        body: StaffTimeOffCreate | StaffTimeOffCreateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> StaffTimeOff:
        """Create time off

         Add whole days or an exact range during which the member is not offered or assigned. Bookings
        already inside it are not cancelled or moved. Requires `Idempotency-Key`. Requires `staff:write`.
        Limited to 120 requests per minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset): Required by this operation. Omitted, the request is refused
                unless the client adds one, as `Talki` and `AsyncTalki` do unless built with
                `auto_idempotency=False`.
            body (StaffTimeOffCreate | StaffTimeOffCreateDict): New time off for one staff member: `all_day: true` with
                `start_date` and `end_date`, or an exact range with `start_at` and `end_at`.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffTimeOff
        """
        return (
            await self.with_raw_response.create_time_off(
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    async def delete(
        self,
        staff_member_id: str,
        *,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> None:
        """Delete a staff member

         Delete a staff member for good, with the services they do and their time off. Refused with
        `staff_member_has_upcoming_bookings` while any of their bookings is still to come or under way: set
        `is_active: false` instead, which stops new bookings with them and keeps those. Past and cancelled
        bookings stay, with `staff_member_id` null. Requires `staff:write`. Limited to 120 requests per
        minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset):

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            None
        """
        (
            await self.with_raw_response.delete(
                staff_member_id=staff_member_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    async def delete_time_off(
        self,
        staff_member_id: str,
        time_off_id: str,
        *,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> None:
        """Delete time off

         Remove time off. The member can be offered and assigned in that time again. Requires `staff:write`.
        Limited to 120 requests per minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            time_off_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset):

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            None
        """
        (
            await self.with_raw_response.delete_time_off(
                staff_member_id=staff_member_id,
                time_off_id=time_off_id,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    async def get(
        self,
        staff_member_id: str,
        *,
        talki_version: str | Unset = UNSET,
    ) -> StaffMember:
        """Retrieve a staff member

         Return one staff member belonging to the account, with the services they do. Requires `staff:read`.
        Limited to 600 requests per minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffMember
        """
        return (
            await self.with_raw_response.get(
                staff_member_id=staff_member_id,
                talki_version=talki_version,
            )
        ).parse()

    async def list_time_off(
        self,
        staff_member_id: str,
        *,
        from_: datetime.date | None | Unset = UNSET,
        to: datetime.date | None | Unset = UNSET,
        talki_version: str | Unset = UNSET,
    ) -> StaffTimeOffList:
        """List a staff member's time off

         Return the member's time off overlapping a range of local days, earliest first, in one page.
        Requires `staff:read`. Limited to 600 requests per minute per account (API key) or per installation
        (OAuth).

        Args:
            staff_member_id (str):
            from_ (datetime.date | None | Unset): First day to list, `YYYY-MM-DD`. Defaults to today.
            to (datetime.date | None | Unset): Last day to list, included, `YYYY-MM-DD`. Defaults to a
                year after `from`. At most 366 days after `from`.
            talki_version (str | Unset):  Example: 2026-10-01.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffTimeOffList
        """
        return (
            await self.with_raw_response.list_time_off(
                staff_member_id=staff_member_id,
                from_=from_,
                to=to,
                talki_version=talki_version,
            )
        ).parse()

    async def replace_services(
        self,
        staff_member_id: str,
        *,
        body: StaffMemberServices | StaffMemberServicesDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> StaffMember:
        """Replace a staff member's services

         Replace the whole set of services a staff member does with services of their location. Bookings
        already made keep their member. Requires `staff:write`. Limited to 120 requests per minute per
        account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset):
            body (StaffMemberServices | StaffMemberServicesDict): The whole set of services a staff member does, replacing the
                one they have. Bookings already made keep their member.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffMember
        """
        return (
            await self.with_raw_response.replace_services(
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    async def update(
        self,
        staff_member_id: str,
        *,
        body: StaffMemberUpdate | StaffMemberUpdateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> StaffMember:
        """Update a staff member

         Change a staff member's name, colour, active state, position or weekly hours; omitted fields stay
        unchanged. Bookings already made keep their member. Requires `staff:write`. Limited to 120 requests
        per minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset):
            body (StaffMemberUpdate | StaffMemberUpdateDict): Changes to a staff member. Omitted fields stay unchanged.
                Bookings already made keep their member.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffMember
        """
        return (
            await self.with_raw_response.update(
                staff_member_id=staff_member_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    async def update_time_off(
        self,
        staff_member_id: str,
        time_off_id: str,
        *,
        body: StaffTimeOffUpdate | StaffTimeOffUpdateDict,
        talki_version: str | Unset = UNSET,
        idempotency_key: str | Unset = UNSET,
    ) -> StaffTimeOff:
        """Update time off

         Change time off; omitted fields stay unchanged. To move it, send the whole new window. Requires
        `staff:write`. Limited to 120 requests per minute per account (API key) or per installation (OAuth).

        Args:
            staff_member_id (str):
            time_off_id (str):
            talki_version (str | Unset):  Example: 2026-10-01.
            idempotency_key (str | Unset):
            body (StaffTimeOffUpdate | StaffTimeOffUpdateDict): A partial edit of time off. To move it, send the whole new
                window; changing `all_day` also needs it.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            StaffTimeOff
        """
        return (
            await self.with_raw_response.update_time_off(
                staff_member_id=staff_member_id,
                time_off_id=time_off_id,
                body=body,
                talki_version=talki_version,
                idempotency_key=idempotency_key,
            )
        ).parse()

    def list(
        self,
        *,
        limit: int | Unset = 50,
        cursor: None | str | Unset = UNSET,
        location_id: None | str | Unset = UNSET,
        talki_version: str | Unset = UNSET,
    ) -> _pagination.AsyncPager[StaffMember]:
        """List staff member changes

         Walk the staff member change feed in commit order. A member moves when the services they do or their
        time off change too. Walking from no cursor until `has_more` is false reads every current member,
        active or not. Requires `staff:read`. Limited to 600 requests per minute per account (API key) or
        per installation (OAuth).

        Args:
            limit (int | Unset): Maximum number of staff members to return. Default: 50.
            cursor (None | str | Unset): Opaque position in the change feed, from a previous
                response's `next_cursor`. Omit to start from the beginning. Store the last one you
                received: it is how you resume a sync without re-reading every member. Not interchangeable
                with another endpoint's cursor.
            location_id (None | str | Unset): Only the records of this location, an id from `GET
                /v1/locations` (inactive ones included). Omit for every location: each record carries its
                `location_id`. Allowed on the change feed, because a record never changes location; a
                cursor is then bound to the location it was issued for, and refused with `invalid_cursor`
                under another `location_id` or without one.
            talki_version (str | Unset):  Example: 2026-10-01.

        Raises:
            talki.ApiError: The API answered with an error, as the subclass for its `type`.
            httpx.TimeoutException: If the request takes longer than the client's timeout.

        Returns:
            AsyncPager[StaffMember]: Awaited, this page (an `AsyncPage`). Iterated with `async for`,
            every row from here on, fetching the pages as it goes.
        """

        async def first() -> _pagination.AsyncPage[StaffMember]:
            return (
                await self.with_raw_response.list(
                    limit=limit,
                    cursor=cursor,
                    location_id=location_id,
                    talki_version=talki_version,
                )
            ).parse()

        return _pagination.AsyncPager(first)
