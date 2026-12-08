from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_type_error import CreateTypeErrorBody, create_type_error_mapper
from ..errors.delete_type_error import DeleteTypeErrorBody, delete_type_error_mapper
from ..errors.get_type_error import GetTypeErrorBody, get_type_error_mapper
from ..errors.list_types_error import ListTypesErrorBody, list_types_error_mapper
from ..models.enums.x_amz_target_amazon_keyspaces_type_api import XAmzTargetAmazonKeyspacesTypeApiOrStr
from ..models.enums.x_amz_target_delete_type import XAmzTargetDeleteTypeOrStr
from ..models.enums.x_amz_target_get_type import XAmzTargetGetTypeOrStr
from ..models.enums.x_amz_target_list_types import XAmzTargetListTypesOrStr
from ..server.server import Server


class TypeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TypeApiWithRawResponse(client, server, auth)

    def create_type(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesTypeApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The CreateType operation creates a new user-defined type in the specified keyspace. To configure the required
        permissions, see Permissions to create a UDT in the Amazon Keyspaces Developer Guide. For more information, see
        User-defined types (UDTs) in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_type(x_amz_target, request_options=request_options))

    def delete_type(
        self, x_amz_target: XAmzTargetDeleteTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The DeleteType operation deletes a user-defined type (UDT). You can only delete a type that is not used in a
        table or another UDT. To configure the required permissions, see Permissions to delete a UDT in the Amazon
        Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_type(x_amz_target, request_options=request_options))

    def get_type(
        self, x_amz_target: XAmzTargetGetTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The GetType operation returns information about the type, for example the field definitions, the timestamp
        when the type was last modified, the level of nesting, the status, and details about if the type is used in
        other types and tables. To read keyspace metadata using GetType, the IAM principal needs Select action
        permissions for the system keyspace. To configure the required permissions, see Permissions to view a UDT in the
        Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_type(x_amz_target, request_options=request_options))

    def list_types(
        self, x_amz_target: XAmzTargetListTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The ListTypes operation returns a list of types for a specified keyspace. To read keyspace metadata using
        ListTypes, the IAM principal needs Select action permissions for the system keyspace. To configure the required
        permissions, see Permissions to view a UDT in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_types(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TypeApiWithRawResponse:
        return self._with_raw_response


class AsyncTypeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTypeApiWithRawResponse(client, server, auth)

    async def create_type(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesTypeApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The CreateType operation creates a new user-defined type in the specified keyspace. To configure the required
        permissions, see Permissions to create a UDT in the Amazon Keyspaces Developer Guide. For more information, see
        User-defined types (UDTs) in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_type(x_amz_target, request_options=request_options))

    async def delete_type(
        self, x_amz_target: XAmzTargetDeleteTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The DeleteType operation deletes a user-defined type (UDT). You can only delete a type that is not used in a
        table or another UDT. To configure the required permissions, see Permissions to delete a UDT in the Amazon
        Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_type(x_amz_target, request_options=request_options))

    async def get_type(
        self, x_amz_target: XAmzTargetGetTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The GetType operation returns information about the type, for example the field definitions, the timestamp
        when the type was last modified, the level of nesting, the status, and details about if the type is used in
        other types and tables. To read keyspace metadata using GetType, the IAM principal needs Select action
        permissions for the system keyspace. To configure the required permissions, see Permissions to view a UDT in the
        Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_type(x_amz_target, request_options=request_options))

    async def list_types(
        self, x_amz_target: XAmzTargetListTypesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The ListTypes operation returns a list of types for a specified keyspace. To read keyspace metadata using
        ListTypes, the IAM principal needs Select action permissions for the system keyspace. To configure the required
        permissions, see Permissions to view a UDT in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_types(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTypeApiWithRawResponse:
        return self._with_raw_response


class TypeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_type(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesTypeApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTypeErrorBody]:
        """The CreateType operation creates a new user-defined type in the specified keyspace. To configure the required
        permissions, see Permissions to create a UDT in the Amazon Keyspaces Developer Guide. For more information, see
        User-defined types (UDTs) in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateType"),
            headers=[
                param[XAmzTargetAmazonKeyspacesTypeApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_type_error_mapper,
            request_options=request_options,
        )

    def delete_type(
        self, x_amz_target: XAmzTargetDeleteTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTypeErrorBody]:
        """The DeleteType operation deletes a user-defined type (UDT). You can only delete a type that is not used in a
        table or another UDT. To configure the required permissions, see Permissions to delete a UDT in the Amazon
        Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteType"),
            headers=[
                param[XAmzTargetDeleteTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_type_error_mapper,
            request_options=request_options,
        )

    def get_type(
        self, x_amz_target: XAmzTargetGetTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTypeErrorBody]:
        """The GetType operation returns information about the type, for example the field definitions, the timestamp
        when the type was last modified, the level of nesting, the status, and details about if the type is used in
        other types and tables. To read keyspace metadata using GetType, the IAM principal needs Select action
        permissions for the system keyspace. To configure the required permissions, see Permissions to view a UDT in the
        Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetType"),
            headers=[
                param[XAmzTargetGetTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_type_error_mapper,
            request_options=request_options,
        )

    def list_types(
        self, x_amz_target: XAmzTargetListTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTypesErrorBody]:
        """The ListTypes operation returns a list of types for a specified keyspace. To read keyspace metadata using
        ListTypes, the IAM principal needs Select action permissions for the system keyspace. To configure the required
        permissions, see Permissions to view a UDT in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTypes"),
            headers=[
                param[XAmzTargetListTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_types_error_mapper,
            request_options=request_options,
        )


class AsyncTypeApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_type(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesTypeApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTypeErrorBody]:
        """The CreateType operation creates a new user-defined type in the specified keyspace. To configure the required
        permissions, see Permissions to create a UDT in the Amazon Keyspaces Developer Guide. For more information, see
        User-defined types (UDTs) in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateType"),
            headers=[
                param[XAmzTargetAmazonKeyspacesTypeApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_type_error_mapper,
            request_options=request_options,
        )

    async def delete_type(
        self, x_amz_target: XAmzTargetDeleteTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTypeErrorBody]:
        """The DeleteType operation deletes a user-defined type (UDT). You can only delete a type that is not used in a
        table or another UDT. To configure the required permissions, see Permissions to delete a UDT in the Amazon
        Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteType"),
            headers=[
                param[XAmzTargetDeleteTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_type_error_mapper,
            request_options=request_options,
        )

    async def get_type(
        self, x_amz_target: XAmzTargetGetTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTypeErrorBody]:
        """The GetType operation returns information about the type, for example the field definitions, the timestamp
        when the type was last modified, the level of nesting, the status, and details about if the type is used in
        other types and tables. To read keyspace metadata using GetType, the IAM principal needs Select action
        permissions for the system keyspace. To configure the required permissions, see Permissions to view a UDT in the
        Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetType"),
            headers=[
                param[XAmzTargetGetTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_type_error_mapper,
            request_options=request_options,
        )

    async def list_types(
        self, x_amz_target: XAmzTargetListTypesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTypesErrorBody]:
        """The ListTypes operation returns a list of types for a specified keyspace. To read keyspace metadata using
        ListTypes, the IAM principal needs Select action permissions for the system keyspace. To configure the required
        permissions, see Permissions to view a UDT in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTypes"),
            headers=[
                param[XAmzTargetListTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_types_error_mapper,
            request_options=request_options,
        )
