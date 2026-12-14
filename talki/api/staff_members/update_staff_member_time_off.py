from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_envelope import ErrorEnvelope
from ...models.staff_time_off import StaffTimeOff
from ...models.staff_time_off_update import StaffTimeOffUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    staff_member_id: str,
    time_off_id: str,
    *,
    body: StaffTimeOffUpdate,
    talki_version: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(talki_version, Unset):
        headers["Talki-Version"] = talki_version

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/staff/{staff_member_id}/time_off/{time_off_id}".format(
            staff_member_id=quote(str(staff_member_id), safe=""),
            time_off_id=quote(str(time_off_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _is_envelope(response: httpx.Response) -> bool:
    """Whether an error answer is the API's `{"error": {…}}`."""
    if "json" not in response.headers.get("content-type", ""):
        return False
    try:
        body = response.json()
    except ValueError:
        return False
    return isinstance(body, dict) and isinstance(body.get("error"), dict)


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorEnvelope | StaffTimeOff | None:
    if response.status_code >= 400 and not _is_envelope(response):
        if client.raise_on_unexpected_status:
            raise errors.UnexpectedStatus(response.status_code, response.content)
        return None
    if response.status_code == 200:
        response_200 = StaffTimeOff.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorEnvelope.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorEnvelope.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorEnvelope.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ErrorEnvelope.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorEnvelope.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ErrorEnvelope.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = ErrorEnvelope.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ErrorEnvelope.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorEnvelope | StaffTimeOff]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    staff_member_id: str,
    time_off_id: str,
    *,
    client: AuthenticatedClient,
    body: StaffTimeOffUpdate,
    talki_version: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ErrorEnvelope | StaffTimeOff]:
    """Update time off

     Change time off; omitted fields stay unchanged. To move it, send the whole new window. Requires
    `staff:write`. Limited to 120 requests per minute per account (API key) or per installation (OAuth).

    Args:
        staff_member_id (str):
        time_off_id (str):
        talki_version (str | Unset):  Example: 2026-10-01.
        idempotency_key (str | Unset):
        body (StaffTimeOffUpdate): A partial edit of time off. To move it, send the whole new
            window; changing `all_day` also needs it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorEnvelope | StaffTimeOff]
    """

    kwargs = _get_kwargs(
        staff_member_id=staff_member_id,
        time_off_id=time_off_id,
        body=body,
        talki_version=talki_version,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    staff_member_id: str,
    time_off_id: str,
    *,
    client: AuthenticatedClient,
    body: StaffTimeOffUpdate,
    talki_version: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ErrorEnvelope | StaffTimeOff | None:
    """Update time off

     Change time off; omitted fields stay unchanged. To move it, send the whole new window. Requires
    `staff:write`. Limited to 120 requests per minute per account (API key) or per installation (OAuth).

    Args:
        staff_member_id (str):
        time_off_id (str):
        talki_version (str | Unset):  Example: 2026-10-01.
        idempotency_key (str | Unset):
        body (StaffTimeOffUpdate): A partial edit of time off. To move it, send the whole new
            window; changing `all_day` also needs it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorEnvelope | StaffTimeOff
    """

    return sync_detailed(
        staff_member_id=staff_member_id,
        time_off_id=time_off_id,
        client=client,
        body=body,
        talki_version=talki_version,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    staff_member_id: str,
    time_off_id: str,
    *,
    client: AuthenticatedClient,
    body: StaffTimeOffUpdate,
    talki_version: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ErrorEnvelope | StaffTimeOff]:
    """Update time off

     Change time off; omitted fields stay unchanged. To move it, send the whole new window. Requires
    `staff:write`. Limited to 120 requests per minute per account (API key) or per installation (OAuth).

    Args:
        staff_member_id (str):
        time_off_id (str):
        talki_version (str | Unset):  Example: 2026-10-01.
        idempotency_key (str | Unset):
        body (StaffTimeOffUpdate): A partial edit of time off. To move it, send the whole new
            window; changing `all_day` also needs it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorEnvelope | StaffTimeOff]
    """

    kwargs = _get_kwargs(
        staff_member_id=staff_member_id,
        time_off_id=time_off_id,
        body=body,
        talki_version=talki_version,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    staff_member_id: str,
    time_off_id: str,
    *,
    client: AuthenticatedClient,
    body: StaffTimeOffUpdate,
    talki_version: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ErrorEnvelope | StaffTimeOff | None:
    """Update time off

     Change time off; omitted fields stay unchanged. To move it, send the whole new window. Requires
    `staff:write`. Limited to 120 requests per minute per account (API key) or per installation (OAuth).

    Args:
        staff_member_id (str):
        time_off_id (str):
        talki_version (str | Unset):  Example: 2026-10-01.
        idempotency_key (str | Unset):
        body (StaffTimeOffUpdate): A partial edit of time off. To move it, send the whole new
            window; changing `all_day` also needs it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorEnvelope | StaffTimeOff
    """

    return (
        await asyncio_detailed(
            staff_member_id=staff_member_id,
            time_off_id=time_off_id,
            client=client,
            body=body,
            talki_version=talki_version,
            idempotency_key=idempotency_key,
        )
    ).parsed
