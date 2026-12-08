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
from ..errors.create_table_error import CreateTableErrorBody, create_table_error_mapper
from ..errors.delete_table_error import DeleteTableErrorBody, delete_table_error_mapper
from ..errors.get_table_error import GetTableErrorBody, get_table_error_mapper
from ..errors.list_tables_error import ListTablesErrorBody, list_tables_error_mapper
from ..errors.restore_table_error import RestoreTableErrorBody, restore_table_error_mapper
from ..errors.update_table_error import UpdateTableErrorBody, update_table_error_mapper
from ..models.enums.x_amz_target_amazon_keyspaces_tables_api import XAmzTargetAmazonKeyspacesTablesApiOrStr
from ..models.enums.x_amz_target_delete_table import XAmzTargetDeleteTableOrStr
from ..models.enums.x_amz_target_get_table import XAmzTargetGetTableOrStr
from ..models.enums.x_amz_target_list_tables import XAmzTargetListTablesOrStr
from ..models.enums.x_amz_target_restore_table import XAmzTargetRestoreTableOrStr
from ..models.enums.x_amz_target_update_table import XAmzTargetUpdateTableOrStr
from ..server.server import Server


class Tables:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TablesWithRawResponse(client, server, auth)

    def create_table(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesTablesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The CreateTable operation adds a new table to the specified keyspace. Within a keyspace, table names must be
        unique. CreateTable is an asynchronous operation. When the request is received, the status of the table is set
        to CREATING. You can monitor the creation status of the new table by using the GetTable operation, which returns
        the current status of the table. You can start using a table when the status is ACTIVE. For more information,
        see Create a table in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_table(x_amz_target, request_options=request_options))

    def delete_table(
        self, x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The DeleteTable operation deletes a table and all of its data. After a DeleteTable request is received, the
        specified table is in the DELETING state until Amazon Keyspaces completes the deletion. If the table is in the
        ACTIVE state, you can delete it. If a table is either in the CREATING or UPDATING states, then Amazon Keyspaces
        returns a ResourceInUseException. If the specified table does not exist, Amazon Keyspaces returns a
        ResourceNotFoundException. If the table is already in the DELETING state, no error is returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_table(x_amz_target, request_options=request_options))

    def get_table(
        self, x_amz_target: XAmzTargetGetTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the table, including the table's name and current status, the keyspace name,
        configuration settings, and metadata. To read table metadata using GetTable, the IAM principal needs Select
        action permissions for the table and the system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_table(x_amz_target, request_options=request_options))

    def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The ListTables operation returns a list of tables for a specified keyspace. To read keyspace metadata using
        ListTables, the IAM principal needs Select action permissions for the system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tables(x_amz_target, request_options=request_options))

    def restore_table(
        self, x_amz_target: XAmzTargetRestoreTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Restores the table to the specified point in time within the earliest_restorable_timestamp and the current
        time. For more information about restore points, see Time window for PITR continuous backups in the Amazon
        Keyspaces Developer Guide. Any number of users can execute up to 4 concurrent restores (any type of restore) in
        a given account. When you restore using point in time recovery, Amazon Keyspaces restores your source table's
        schema and data to the state based on the selected timestamp (day:hour:minute:second) to a new table. The Time
        to Live (TTL) settings are also restored to the state based on the selected timestamp. In addition to the
        table's schema, data, and TTL settings, RestoreTable restores the capacity mode, auto scaling settings,
        encryption settings, and point-in-time recovery settings from the source table. Unlike the table's schema data
        and TTL settings, which are restored based on the selected timestamp, these settings are always restored based
        on the table's settings as of the current time or when the table was deleted. You can also overwrite these
        settings during restore: Read/write capacity mode Provisioned throughput capacity units Auto scaling settings
        Poin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.restore_table(x_amz_target, request_options=request_options))

    def update_table(
        self, x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds new columns to the table or updates one of the table's settings, for example capacity mode, auto
        scaling, encryption, point-in-time recovery, or ttl settings. Note that you can only update one specific table
        setting per update operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_table(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TablesWithRawResponse:
        return self._with_raw_response


class AsyncTables:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTablesWithRawResponse(client, server, auth)

    async def create_table(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesTablesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The CreateTable operation adds a new table to the specified keyspace. Within a keyspace, table names must be
        unique. CreateTable is an asynchronous operation. When the request is received, the status of the table is set
        to CREATING. You can monitor the creation status of the new table by using the GetTable operation, which returns
        the current status of the table. You can start using a table when the status is ACTIVE. For more information,
        see Create a table in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_table(x_amz_target, request_options=request_options))

    async def delete_table(
        self, x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The DeleteTable operation deletes a table and all of its data. After a DeleteTable request is received, the
        specified table is in the DELETING state until Amazon Keyspaces completes the deletion. If the table is in the
        ACTIVE state, you can delete it. If a table is either in the CREATING or UPDATING states, then Amazon Keyspaces
        returns a ResourceInUseException. If the specified table does not exist, Amazon Keyspaces returns a
        ResourceNotFoundException. If the table is already in the DELETING state, no error is returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_table(x_amz_target, request_options=request_options))

    async def get_table(
        self, x_amz_target: XAmzTargetGetTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the table, including the table's name and current status, the keyspace name,
        configuration settings, and metadata. To read table metadata using GetTable, the IAM principal needs Select
        action permissions for the table and the system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_table(x_amz_target, request_options=request_options))

    async def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """The ListTables operation returns a list of tables for a specified keyspace. To read keyspace metadata using
        ListTables, the IAM principal needs Select action permissions for the system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_tables(x_amz_target, request_options=request_options))

    async def restore_table(
        self, x_amz_target: XAmzTargetRestoreTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Restores the table to the specified point in time within the earliest_restorable_timestamp and the current
        time. For more information about restore points, see Time window for PITR continuous backups in the Amazon
        Keyspaces Developer Guide. Any number of users can execute up to 4 concurrent restores (any type of restore) in
        a given account. When you restore using point in time recovery, Amazon Keyspaces restores your source table's
        schema and data to the state based on the selected timestamp (day:hour:minute:second) to a new table. The Time
        to Live (TTL) settings are also restored to the state based on the selected timestamp. In addition to the
        table's schema, data, and TTL settings, RestoreTable restores the capacity mode, auto scaling settings,
        encryption settings, and point-in-time recovery settings from the source table. Unlike the table's schema data
        and TTL settings, which are restored based on the selected timestamp, these settings are always restored based
        on the table's settings as of the current time or when the table was deleted. You can also overwrite these
        settings during restore: Read/write capacity mode Provisioned throughput capacity units Auto scaling settings
        Poin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.restore_table(x_amz_target, request_options=request_options))

    async def update_table(
        self, x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds new columns to the table or updates one of the table's settings, for example capacity mode, auto
        scaling, encryption, point-in-time recovery, or ttl settings. Note that you can only update one specific table
        setting per update operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_table(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTablesWithRawResponse:
        return self._with_raw_response


class TablesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_table(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesTablesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTableErrorBody]:
        """The CreateTable operation adds a new table to the specified keyspace. Within a keyspace, table names must be
        unique. CreateTable is an asynchronous operation. When the request is received, the status of the table is set
        to CREATING. You can monitor the creation status of the new table by using the GetTable operation, which returns
        the current status of the table. You can start using a table when the status is ACTIVE. For more information,
        see Create a table in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTable"),
            headers=[
                param[XAmzTargetAmazonKeyspacesTablesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_table_error_mapper,
            request_options=request_options,
        )

    def delete_table(
        self, x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTableErrorBody]:
        """The DeleteTable operation deletes a table and all of its data. After a DeleteTable request is received, the
        specified table is in the DELETING state until Amazon Keyspaces completes the deletion. If the table is in the
        ACTIVE state, you can delete it. If a table is either in the CREATING or UPDATING states, then Amazon Keyspaces
        returns a ResourceInUseException. If the specified table does not exist, Amazon Keyspaces returns a
        ResourceNotFoundException. If the table is already in the DELETING state, no error is returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTable"),
            headers=[
                param[XAmzTargetDeleteTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_table_error_mapper,
            request_options=request_options,
        )

    def get_table(
        self, x_amz_target: XAmzTargetGetTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTableErrorBody]:
        """Returns information about the table, including the table's name and current status, the keyspace name,
        configuration settings, and metadata. To read table metadata using GetTable, the IAM principal needs Select
        action permissions for the table and the system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTable"),
            headers=[
                param[XAmzTargetGetTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_table_error_mapper,
            request_options=request_options,
        )

    def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTablesErrorBody]:
        """The ListTables operation returns a list of tables for a specified keyspace. To read keyspace metadata using
        ListTables, the IAM principal needs Select action permissions for the system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTables"),
            headers=[
                param[XAmzTargetListTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tables_error_mapper,
            request_options=request_options,
        )

    def restore_table(
        self, x_amz_target: XAmzTargetRestoreTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RestoreTableErrorBody]:
        """Restores the table to the specified point in time within the earliest_restorable_timestamp and the current
        time. For more information about restore points, see Time window for PITR continuous backups in the Amazon
        Keyspaces Developer Guide. Any number of users can execute up to 4 concurrent restores (any type of restore) in
        a given account. When you restore using point in time recovery, Amazon Keyspaces restores your source table's
        schema and data to the state based on the selected timestamp (day:hour:minute:second) to a new table. The Time
        to Live (TTL) settings are also restored to the state based on the selected timestamp. In addition to the
        table's schema, data, and TTL settings, RestoreTable restores the capacity mode, auto scaling settings,
        encryption settings, and point-in-time recovery settings from the source table. Unlike the table's schema data
        and TTL settings, which are restored based on the selected timestamp, these settings are always restored based
        on the table's settings as of the current time or when the table was deleted. You can also overwrite these
        settings during restore: Read/write capacity mode Provisioned throughput capacity units Auto scaling settings
        Poin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreTable"),
            headers=[
                param[XAmzTargetRestoreTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=restore_table_error_mapper,
            request_options=request_options,
        )

    def update_table(
        self, x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTableErrorBody]:
        """Adds new columns to the table or updates one of the table's settings, for example capacity mode, auto
        scaling, encryption, point-in-time recovery, or ttl settings. Note that you can only update one specific table
        setting per update operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTable"),
            headers=[
                param[XAmzTargetUpdateTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_table_error_mapper,
            request_options=request_options,
        )


class AsyncTablesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_table(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesTablesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTableErrorBody]:
        """The CreateTable operation adds a new table to the specified keyspace. Within a keyspace, table names must be
        unique. CreateTable is an asynchronous operation. When the request is received, the status of the table is set
        to CREATING. You can monitor the creation status of the new table by using the GetTable operation, which returns
        the current status of the table. You can start using a table when the status is ACTIVE. For more information,
        see Create a table in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTable"),
            headers=[
                param[XAmzTargetAmazonKeyspacesTablesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_table_error_mapper,
            request_options=request_options,
        )

    async def delete_table(
        self, x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTableErrorBody]:
        """The DeleteTable operation deletes a table and all of its data. After a DeleteTable request is received, the
        specified table is in the DELETING state until Amazon Keyspaces completes the deletion. If the table is in the
        ACTIVE state, you can delete it. If a table is either in the CREATING or UPDATING states, then Amazon Keyspaces
        returns a ResourceInUseException. If the specified table does not exist, Amazon Keyspaces returns a
        ResourceNotFoundException. If the table is already in the DELETING state, no error is returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTable"),
            headers=[
                param[XAmzTargetDeleteTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_table_error_mapper,
            request_options=request_options,
        )

    async def get_table(
        self, x_amz_target: XAmzTargetGetTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetTableErrorBody]:
        """Returns information about the table, including the table's name and current status, the keyspace name,
        configuration settings, and metadata. To read table metadata using GetTable, the IAM principal needs Select
        action permissions for the table and the system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTable"),
            headers=[
                param[XAmzTargetGetTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_table_error_mapper,
            request_options=request_options,
        )

    async def list_tables(
        self, x_amz_target: XAmzTargetListTablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTablesErrorBody]:
        """The ListTables operation returns a list of tables for a specified keyspace. To read keyspace metadata using
        ListTables, the IAM principal needs Select action permissions for the system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTables"),
            headers=[
                param[XAmzTargetListTablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tables_error_mapper,
            request_options=request_options,
        )

    async def restore_table(
        self, x_amz_target: XAmzTargetRestoreTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RestoreTableErrorBody]:
        """Restores the table to the specified point in time within the earliest_restorable_timestamp and the current
        time. For more information about restore points, see Time window for PITR continuous backups in the Amazon
        Keyspaces Developer Guide. Any number of users can execute up to 4 concurrent restores (any type of restore) in
        a given account. When you restore using point in time recovery, Amazon Keyspaces restores your source table's
        schema and data to the state based on the selected timestamp (day:hour:minute:second) to a new table. The Time
        to Live (TTL) settings are also restored to the state based on the selected timestamp. In addition to the
        table's schema, data, and TTL settings, RestoreTable restores the capacity mode, auto scaling settings,
        encryption settings, and point-in-time recovery settings from the source table. Unlike the table's schema data
        and TTL settings, which are restored based on the selected timestamp, these settings are always restored based
        on the table's settings as of the current time or when the table was deleted. You can also overwrite these
        settings during restore: Read/write capacity mode Provisioned throughput capacity units Auto scaling settings
        Poin

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RestoreTable"),
            headers=[
                param[XAmzTargetRestoreTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=restore_table_error_mapper,
            request_options=request_options,
        )

    async def update_table(
        self, x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTableErrorBody]:
        """Adds new columns to the table or updates one of the table's settings, for example capacity mode, auto
        scaling, encryption, point-in-time recovery, or ttl settings. Note that you can only update one specific table
        setting per update operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTable"),
            headers=[
                param[XAmzTargetUpdateTableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_table_error_mapper,
            request_options=request_options,
        )
