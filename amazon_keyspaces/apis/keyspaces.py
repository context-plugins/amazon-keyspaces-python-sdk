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
from ..errors.create_keyspace_error import CreateKeyspaceErrorBody, create_keyspace_error_mapper
from ..errors.delete_keyspace_error import DeleteKeyspaceErrorBody, delete_keyspace_error_mapper
from ..errors.get_keyspace_error import GetKeyspaceErrorBody, get_keyspace_error_mapper
from ..errors.list_keyspaces_error import ListKeyspacesErrorBody, list_keyspaces_error_mapper
from ..errors.update_keyspace_error import UpdateKeyspaceErrorBody, update_keyspace_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_keyspace import XAmzTargetDeleteKeyspaceOrStr
from ..models.enums.x_amz_target_get_keyspace import XAmzTargetGetKeyspaceOrStr
from ..models.enums.x_amz_target_list_keyspaces import XAmzTargetListKeyspacesOrStr
from ..models.enums.x_amz_target_update_keyspace import XAmzTargetUpdateKeyspaceOrStr
from ..server.server import Server


class Keyspaces:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = KeyspacesWithRawResponse(client, server, auth)

    def create_keyspace(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The CreateKeyspace operation adds a new keyspace to your account. In an Amazon Web Services account, keyspace
        names must be unique within each Region. CreateKeyspace is an asynchronous operation. You can monitor the
        creation status of the new keyspace by using the GetKeyspace operation. For more information, see Create a
        keyspace in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_keyspace(x_amz_target, request_options=request_options))

    def delete_keyspace(
        self, x_amz_target: XAmzTargetDeleteKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The DeleteKeyspace operation deletes a keyspace and all of its tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_keyspace(x_amz_target, request_options=request_options))

    def get_keyspace(
        self, x_amz_target: XAmzTargetGetKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the name of the specified keyspace, the Amazon Resource Name (ARN), the replication strategy, the
        Amazon Web Services Regions of a multi-Region keyspace, and the status of newly added Regions after an
        UpdateKeyspace operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_keyspace(x_amz_target, request_options=request_options))

    def list_keyspaces(
        self, x_amz_target: XAmzTargetListKeyspacesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The ListKeyspaces operation returns a list of keyspaces.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_keyspaces(x_amz_target, request_options=request_options))

    def update_keyspace(
        self, x_amz_target: XAmzTargetUpdateKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds a new Amazon Web Services Region to the keyspace. You can add a new Region to a keyspace that is either
        a single or a multi-Region keyspace. Amazon Keyspaces is going to replicate all tables in the keyspace to the
        new Region. To successfully replicate all tables to the new Region, they must use client-side timestamps for
        conflict resolution. To enable client-side timestamps, specify clientSideTimestamps.status = enabled when
        invoking the API. For more information about client-side timestamps, see Client-side timestamps in Amazon
        Keyspaces in the Amazon Keyspaces Developer Guide. To add a Region to a keyspace using the UpdateKeyspace API,
        the IAM principal needs permissions for the following IAM actions: cassandra:Alter
        cassandra:AlterMultiRegionResource cassandra:Create cassandra:CreateMultiRegionResource cassandra:Select
        cassandra:SelectMultiRegionResource cassandra:Modify cassandra:ModifyMultiRegionResource If the keyspace
        contains a table that is configured in provisioned mode with auto scaling enabled, the following additional IAM
        actions need to be allowed. application-autoscaling:RegisterScalableTarget
        application-autoscaling:DeregisterScalableTarget application-autoscal

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_keyspace(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> KeyspacesWithRawResponse:
        return self._with_raw_response


class AsyncKeyspaces:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncKeyspacesWithRawResponse(client, server, auth)

    async def create_keyspace(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The CreateKeyspace operation adds a new keyspace to your account. In an Amazon Web Services account, keyspace
        names must be unique within each Region. CreateKeyspace is an asynchronous operation. You can monitor the
        creation status of the new keyspace by using the GetKeyspace operation. For more information, see Create a
        keyspace in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_keyspace(x_amz_target, request_options=request_options))

    async def delete_keyspace(
        self, x_amz_target: XAmzTargetDeleteKeyspaceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The DeleteKeyspace operation deletes a keyspace and all of its tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_keyspace(x_amz_target, request_options=request_options))

    async def get_keyspace(
        self, x_amz_target: XAmzTargetGetKeyspaceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the name of the specified keyspace, the Amazon Resource Name (ARN), the replication strategy, the
        Amazon Web Services Regions of a multi-Region keyspace, and the status of newly added Regions after an
        UpdateKeyspace operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_keyspace(x_amz_target, request_options=request_options))

    async def list_keyspaces(
        self, x_amz_target: XAmzTargetListKeyspacesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The ListKeyspaces operation returns a list of keyspaces.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_keyspaces(x_amz_target, request_options=request_options))

    async def update_keyspace(
        self, x_amz_target: XAmzTargetUpdateKeyspaceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds a new Amazon Web Services Region to the keyspace. You can add a new Region to a keyspace that is either
        a single or a multi-Region keyspace. Amazon Keyspaces is going to replicate all tables in the keyspace to the
        new Region. To successfully replicate all tables to the new Region, they must use client-side timestamps for
        conflict resolution. To enable client-side timestamps, specify clientSideTimestamps.status = enabled when
        invoking the API. For more information about client-side timestamps, see Client-side timestamps in Amazon
        Keyspaces in the Amazon Keyspaces Developer Guide. To add a Region to a keyspace using the UpdateKeyspace API,
        the IAM principal needs permissions for the following IAM actions: cassandra:Alter
        cassandra:AlterMultiRegionResource cassandra:Create cassandra:CreateMultiRegionResource cassandra:Select
        cassandra:SelectMultiRegionResource cassandra:Modify cassandra:ModifyMultiRegionResource If the keyspace
        contains a table that is configured in provisioned mode with auto scaling enabled, the following additional IAM
        actions need to be allowed. application-autoscaling:RegisterScalableTarget
        application-autoscaling:DeregisterScalableTarget application-autoscal

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_keyspace(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncKeyspacesWithRawResponse:
        return self._with_raw_response


class KeyspacesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_keyspace(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateKeyspaceErrorBody]:
        """The CreateKeyspace operation adds a new keyspace to your account. In an Amazon Web Services account, keyspace
        names must be unique within each Region. CreateKeyspace is an asynchronous operation. You can monitor the
        creation status of the new keyspace by using the GetKeyspace operation. For more information, see Create a
        keyspace in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateKeyspace"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_keyspace_error_mapper,
            request_options=request_options,
        )

    def delete_keyspace(
        self, x_amz_target: XAmzTargetDeleteKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteKeyspaceErrorBody]:
        """The DeleteKeyspace operation deletes a keyspace and all of its tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteKeyspace"),
            headers=[
                param[XAmzTargetDeleteKeyspaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_keyspace_error_mapper,
            request_options=request_options,
        )

    def get_keyspace(
        self, x_amz_target: XAmzTargetGetKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetKeyspaceErrorBody]:
        """Returns the name of the specified keyspace, the Amazon Resource Name (ARN), the replication strategy, the
        Amazon Web Services Regions of a multi-Region keyspace, and the status of newly added Regions after an
        UpdateKeyspace operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyspace"),
            headers=[
                param[XAmzTargetGetKeyspaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_keyspace_error_mapper,
            request_options=request_options,
        )

    def list_keyspaces(
        self, x_amz_target: XAmzTargetListKeyspacesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListKeyspacesErrorBody]:
        """The ListKeyspaces operation returns a list of keyspaces.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListKeyspaces"),
            headers=[
                param[XAmzTargetListKeyspacesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_keyspaces_error_mapper,
            request_options=request_options,
        )

    def update_keyspace(
        self, x_amz_target: XAmzTargetUpdateKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateKeyspaceErrorBody]:
        """Adds a new Amazon Web Services Region to the keyspace. You can add a new Region to a keyspace that is either
        a single or a multi-Region keyspace. Amazon Keyspaces is going to replicate all tables in the keyspace to the
        new Region. To successfully replicate all tables to the new Region, they must use client-side timestamps for
        conflict resolution. To enable client-side timestamps, specify clientSideTimestamps.status = enabled when
        invoking the API. For more information about client-side timestamps, see Client-side timestamps in Amazon
        Keyspaces in the Amazon Keyspaces Developer Guide. To add a Region to a keyspace using the UpdateKeyspace API,
        the IAM principal needs permissions for the following IAM actions: cassandra:Alter
        cassandra:AlterMultiRegionResource cassandra:Create cassandra:CreateMultiRegionResource cassandra:Select
        cassandra:SelectMultiRegionResource cassandra:Modify cassandra:ModifyMultiRegionResource If the keyspace
        contains a table that is configured in provisioned mode with auto scaling enabled, the following additional IAM
        actions need to be allowed. application-autoscaling:RegisterScalableTarget
        application-autoscaling:DeregisterScalableTarget application-autoscal

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateKeyspace"),
            headers=[
                param[XAmzTargetUpdateKeyspaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_keyspace_error_mapper,
            request_options=request_options,
        )


class AsyncKeyspacesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_keyspace(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateKeyspaceErrorBody]:
        """The CreateKeyspace operation adds a new keyspace to your account. In an Amazon Web Services account, keyspace
        names must be unique within each Region. CreateKeyspace is an asynchronous operation. You can monitor the
        creation status of the new keyspace by using the GetKeyspace operation. For more information, see Create a
        keyspace in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateKeyspace"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_keyspace_error_mapper,
            request_options=request_options,
        )

    async def delete_keyspace(
        self, x_amz_target: XAmzTargetDeleteKeyspaceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteKeyspaceErrorBody]:
        """The DeleteKeyspace operation deletes a keyspace and all of its tables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteKeyspace"),
            headers=[
                param[XAmzTargetDeleteKeyspaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_keyspace_error_mapper,
            request_options=request_options,
        )

    async def get_keyspace(
        self, x_amz_target: XAmzTargetGetKeyspaceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetKeyspaceErrorBody]:
        """Returns the name of the specified keyspace, the Amazon Resource Name (ARN), the replication strategy, the
        Amazon Web Services Regions of a multi-Region keyspace, and the status of newly added Regions after an
        UpdateKeyspace operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKeyspace"),
            headers=[
                param[XAmzTargetGetKeyspaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_keyspace_error_mapper,
            request_options=request_options,
        )

    async def list_keyspaces(
        self, x_amz_target: XAmzTargetListKeyspacesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListKeyspacesErrorBody]:
        """The ListKeyspaces operation returns a list of keyspaces.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListKeyspaces"),
            headers=[
                param[XAmzTargetListKeyspacesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_keyspaces_error_mapper,
            request_options=request_options,
        )

    async def update_keyspace(
        self, x_amz_target: XAmzTargetUpdateKeyspaceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateKeyspaceErrorBody]:
        """Adds a new Amazon Web Services Region to the keyspace. You can add a new Region to a keyspace that is either
        a single or a multi-Region keyspace. Amazon Keyspaces is going to replicate all tables in the keyspace to the
        new Region. To successfully replicate all tables to the new Region, they must use client-side timestamps for
        conflict resolution. To enable client-side timestamps, specify clientSideTimestamps.status = enabled when
        invoking the API. For more information about client-side timestamps, see Client-side timestamps in Amazon
        Keyspaces in the Amazon Keyspaces Developer Guide. To add a Region to a keyspace using the UpdateKeyspace API,
        the IAM principal needs permissions for the following IAM actions: cassandra:Alter
        cassandra:AlterMultiRegionResource cassandra:Create cassandra:CreateMultiRegionResource cassandra:Select
        cassandra:SelectMultiRegionResource cassandra:Modify cassandra:ModifyMultiRegionResource If the keyspace
        contains a table that is configured in provisioned mode with auto scaling enabled, the following additional IAM
        actions need to be allowed. application-autoscaling:RegisterScalableTarget
        application-autoscaling:DeregisterScalableTarget application-autoscal

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateKeyspace"),
            headers=[
                param[XAmzTargetUpdateKeyspaceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_keyspace_error_mapper,
            request_options=request_options,
        )
