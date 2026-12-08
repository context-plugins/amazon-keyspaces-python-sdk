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
from ..errors.get_records_error import GetRecordsErrorBody, get_records_error_mapper
from ..errors.get_shard_iterator_error import GetShardIteratorErrorBody, get_shard_iterator_error_mapper
from ..errors.get_stream_error import GetStreamErrorBody, get_stream_error_mapper
from ..errors.get_table_auto_scaling_settings_error import (
    GetTableAutoScalingSettingsErrorBody,
    get_table_auto_scaling_settings_error_mapper,
)
from ..errors.list_streams_error import ListStreamsErrorBody, list_streams_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.enums.x_amz_target_amazon_keyspaces_operations_api import XAmzTargetAmazonKeyspacesOperationsApiOrStr
from ..models.enums.x_amz_target_get_records import XAmzTargetGetRecordsOrStr
from ..models.enums.x_amz_target_get_shard_iterator import XAmzTargetGetShardIteratorOrStr
from ..models.enums.x_amz_target_get_stream import XAmzTargetGetStreamOrStr
from ..models.enums.x_amz_target_list_streams import XAmzTargetListStreamsOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def get_records(
        self, x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves data records from a specified shard in an Amazon Keyspaces data stream. This operation returns a
        collection of data records from the shard, including the primary key columns and information about modifications
        made to the captured table data. Each record represents a single data modification in the Amazon Keyspaces table
        and includes metadata about when the change occurred.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_records(x_amz_target, request_options=request_options))

    def get_shard_iterator(
        self, x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a shard iterator that serves as a bookmark for reading data from a specific position in an Amazon
        Keyspaces data stream's shard. The shard iterator specifies the shard position from which to start reading data
        records sequentially. You can specify whether to begin reading at the latest record, the oldest record, or at a
        particular sequence number within the shard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_shard_iterator(x_amz_target, request_options=request_options))

    def get_stream(
        self, x_amz_target: XAmzTargetGetStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns detailed information about a specific data capture stream for an Amazon Keyspaces table. The
        information includes the stream's Amazon Resource Name (ARN), creation time, current status, retention period,
        shard composition, and associated table details. This operation helps you monitor and manage the configuration
        of your Amazon Keyspaces data streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_stream(x_amz_target, request_options=request_options))

    def get_table_auto_scaling_settings(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns auto scaling related settings of the specified table in JSON format. If the table is a multi-Region
        table, the Amazon Web Services Region specific auto scaling settings of the table are included. Amazon Keyspaces
        auto scaling helps you provision throughput capacity for variable workloads efficiently by increasing and
        decreasing your table's read and write capacity automatically in response to application traffic. For more
        information, see Managing throughput capacity automatically with Amazon Keyspaces auto scaling in the Amazon
        Keyspaces Developer Guide. GetTableAutoScalingSettings can't be used as an action in an IAM policy. To define
        permissions for GetTableAutoScalingSettings, you must allow the following two actions in the IAM policy
        statement's Action element: application-autoscaling:DescribeScalableTargets
        application-autoscaling:DescribeScalingPolicies

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_table_auto_scaling_settings(x_amz_target, request_options=request_options)
        )

    def list_streams(
        self, x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all data capture streams associated with your Amazon Keyspaces account or for a specific
        keyspace or table. The response includes information such as stream ARNs, table associations, creation
        timestamps, and current status. This operation helps you discover and manage all active data streams in your
        Amazon Keyspaces environment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_streams(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all tags associated with the specified Amazon Keyspaces resource. To read keyspace metadata
        using ListTagsForResource, the IAM principal needs Select action permissions for the specified resource and the
        system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates a set of tags with a Amazon Keyspaces resource. You can then activate these user-defined tags so
        that they appear on the Cost Management Console for cost allocation tracking. For more information, see Adding
        tags and labels to Amazon Keyspaces resources in the Amazon Keyspaces Developer Guide. For IAM policy examples
        that show how to control access to Amazon Keyspaces resources based on tags, see Amazon Keyspaces resource
        access based on tags in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the association of tags from a Amazon Keyspaces resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def get_records(
        self, x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves data records from a specified shard in an Amazon Keyspaces data stream. This operation returns a
        collection of data records from the shard, including the primary key columns and information about modifications
        made to the captured table data. Each record represents a single data modification in the Amazon Keyspaces table
        and includes metadata about when the change occurred.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_records(x_amz_target, request_options=request_options))

    async def get_shard_iterator(
        self, x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a shard iterator that serves as a bookmark for reading data from a specific position in an Amazon
        Keyspaces data stream's shard. The shard iterator specifies the shard position from which to start reading data
        records sequentially. You can specify whether to begin reading at the latest record, the oldest record, or at a
        particular sequence number within the shard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_shard_iterator(x_amz_target, request_options=request_options))

    async def get_stream(
        self, x_amz_target: XAmzTargetGetStreamOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns detailed information about a specific data capture stream for an Amazon Keyspaces table. The
        information includes the stream's Amazon Resource Name (ARN), creation time, current status, retention period,
        shard composition, and associated table details. This operation helps you monitor and manage the configuration
        of your Amazon Keyspaces data streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_stream(x_amz_target, request_options=request_options))

    async def get_table_auto_scaling_settings(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns auto scaling related settings of the specified table in JSON format. If the table is a multi-Region
        table, the Amazon Web Services Region specific auto scaling settings of the table are included. Amazon Keyspaces
        auto scaling helps you provision throughput capacity for variable workloads efficiently by increasing and
        decreasing your table's read and write capacity automatically in response to application traffic. For more
        information, see Managing throughput capacity automatically with Amazon Keyspaces auto scaling in the Amazon
        Keyspaces Developer Guide. GetTableAutoScalingSettings can't be used as an action in an IAM policy. To define
        permissions for GetTableAutoScalingSettings, you must allow the following two actions in the IAM policy
        statement's Action element: application-autoscaling:DescribeScalableTargets
        application-autoscaling:DescribeScalingPolicies

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_table_auto_scaling_settings(x_amz_target, request_options=request_options)
        )

    async def list_streams(
        self, x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all data capture streams associated with your Amazon Keyspaces account or for a specific
        keyspace or table. The response includes information such as stream ARNs, table associations, creation
        timestamps, and current status. This operation helps you discover and manage all active data streams in your
        Amazon Keyspaces environment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_streams(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all tags associated with the specified Amazon Keyspaces resource. To read keyspace metadata
        using ListTagsForResource, the IAM principal needs Select action permissions for the specified resource and the
        system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates a set of tags with a Amazon Keyspaces resource. You can then activate these user-defined tags so
        that they appear on the Cost Management Console for cost allocation tracking. For more information, see Adding
        tags and labels to Amazon Keyspaces resources in the Amazon Keyspaces Developer Guide. For IAM policy examples
        that show how to control access to Amazon Keyspaces resources based on tags, see Amazon Keyspaces resource
        access based on tags in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes the association of tags from a Amazon Keyspaces resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_records(
        self, x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRecordsErrorBody]:
        """Retrieves data records from a specified shard in an Amazon Keyspaces data stream. This operation returns a
        collection of data records from the shard, including the primary key columns and information about modifications
        made to the captured table data. Each record represents a single data modification in the Amazon Keyspaces table
        and includes metadata about when the change occurred.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetRecords"),
            headers=[
                param[XAmzTargetGetRecordsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_records_error_mapper,
            request_options=request_options,
        )

    def get_shard_iterator(
        self, x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetShardIteratorErrorBody]:
        """Returns a shard iterator that serves as a bookmark for reading data from a specific position in an Amazon
        Keyspaces data stream's shard. The shard iterator specifies the shard position from which to start reading data
        records sequentially. You can specify whether to begin reading at the latest record, the oldest record, or at a
        particular sequence number within the shard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetShardIterator"),
            headers=[
                param[XAmzTargetGetShardIteratorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_shard_iterator_error_mapper,
            request_options=request_options,
        )

    def get_stream(
        self, x_amz_target: XAmzTargetGetStreamOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetStreamErrorBody]:
        """Returns detailed information about a specific data capture stream for an Amazon Keyspaces table. The
        information includes the stream's Amazon Resource Name (ARN), creation time, current status, retention period,
        shard composition, and associated table details. This operation helps you monitor and manage the configuration
        of your Amazon Keyspaces data streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetStream"),
            headers=[
                param[XAmzTargetGetStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_stream_error_mapper,
            request_options=request_options,
        )

    def get_table_auto_scaling_settings(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTableAutoScalingSettingsErrorBody]:
        """Returns auto scaling related settings of the specified table in JSON format. If the table is a multi-Region
        table, the Amazon Web Services Region specific auto scaling settings of the table are included. Amazon Keyspaces
        auto scaling helps you provision throughput capacity for variable workloads efficiently by increasing and
        decreasing your table's read and write capacity automatically in response to application traffic. For more
        information, see Managing throughput capacity automatically with Amazon Keyspaces auto scaling in the Amazon
        Keyspaces Developer Guide. GetTableAutoScalingSettings can't be used as an action in an IAM policy. To define
        permissions for GetTableAutoScalingSettings, you must allow the following two actions in the IAM policy
        statement's Action element: application-autoscaling:DescribeScalableTargets
        application-autoscaling:DescribeScalingPolicies

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTableAutoScalingSettings"),
            headers=[
                param[XAmzTargetAmazonKeyspacesOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_table_auto_scaling_settings_error_mapper,
            request_options=request_options,
        )

    def list_streams(
        self, x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListStreamsErrorBody]:
        """Returns a list of all data capture streams associated with your Amazon Keyspaces account or for a specific
        keyspace or table. The response includes information such as stream ARNs, table associations, creation
        timestamps, and current status. This operation helps you discover and manage all active data streams in your
        Amazon Keyspaces environment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListStreams"),
            headers=[
                param[XAmzTargetListStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Returns a list of all tags associated with the specified Amazon Keyspaces resource. To read keyspace metadata
        using ListTagsForResource, the IAM principal needs Select action permissions for the specified resource and the
        system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associates a set of tags with a Amazon Keyspaces resource. You can then activate these user-defined tags so
        that they appear on the Cost Management Console for cost allocation tracking. For more information, see Adding
        tags and labels to Amazon Keyspaces resources in the Amazon Keyspaces Developer Guide. For IAM policy examples
        that show how to control access to Amazon Keyspaces resources based on tags, see Amazon Keyspaces resource
        access based on tags in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the association of tags from a Amazon Keyspaces resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_records(
        self, x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRecordsErrorBody]:
        """Retrieves data records from a specified shard in an Amazon Keyspaces data stream. This operation returns a
        collection of data records from the shard, including the primary key columns and information about modifications
        made to the captured table data. Each record represents a single data modification in the Amazon Keyspaces table
        and includes metadata about when the change occurred.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetRecords"),
            headers=[
                param[XAmzTargetGetRecordsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_records_error_mapper,
            request_options=request_options,
        )

    async def get_shard_iterator(
        self, x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetShardIteratorErrorBody]:
        """Returns a shard iterator that serves as a bookmark for reading data from a specific position in an Amazon
        Keyspaces data stream's shard. The shard iterator specifies the shard position from which to start reading data
        records sequentially. You can specify whether to begin reading at the latest record, the oldest record, or at a
        particular sequence number within the shard.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetShardIterator"),
            headers=[
                param[XAmzTargetGetShardIteratorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_shard_iterator_error_mapper,
            request_options=request_options,
        )

    async def get_stream(
        self, x_amz_target: XAmzTargetGetStreamOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetStreamErrorBody]:
        """Returns detailed information about a specific data capture stream for an Amazon Keyspaces table. The
        information includes the stream's Amazon Resource Name (ARN), creation time, current status, retention period,
        shard composition, and associated table details. This operation helps you monitor and manage the configuration
        of your Amazon Keyspaces data streams.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetStream"),
            headers=[
                param[XAmzTargetGetStreamOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_stream_error_mapper,
            request_options=request_options,
        )

    async def get_table_auto_scaling_settings(
        self,
        x_amz_target: XAmzTargetAmazonKeyspacesOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTableAutoScalingSettingsErrorBody]:
        """Returns auto scaling related settings of the specified table in JSON format. If the table is a multi-Region
        table, the Amazon Web Services Region specific auto scaling settings of the table are included. Amazon Keyspaces
        auto scaling helps you provision throughput capacity for variable workloads efficiently by increasing and
        decreasing your table's read and write capacity automatically in response to application traffic. For more
        information, see Managing throughput capacity automatically with Amazon Keyspaces auto scaling in the Amazon
        Keyspaces Developer Guide. GetTableAutoScalingSettings can't be used as an action in an IAM policy. To define
        permissions for GetTableAutoScalingSettings, you must allow the following two actions in the IAM policy
        statement's Action element: application-autoscaling:DescribeScalableTargets
        application-autoscaling:DescribeScalingPolicies

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTableAutoScalingSettings"),
            headers=[
                param[XAmzTargetAmazonKeyspacesOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_table_auto_scaling_settings_error_mapper,
            request_options=request_options,
        )

    async def list_streams(
        self, x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListStreamsErrorBody]:
        """Returns a list of all data capture streams associated with your Amazon Keyspaces account or for a specific
        keyspace or table. The response includes information such as stream ARNs, table associations, creation
        timestamps, and current status. This operation helps you discover and manage all active data streams in your
        Amazon Keyspaces environment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListStreams"),
            headers=[
                param[XAmzTargetListStreamsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Returns a list of all tags associated with the specified Amazon Keyspaces resource. To read keyspace metadata
        using ListTagsForResource, the IAM principal needs Select action permissions for the specified resource and the
        system keyspace.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associates a set of tags with a Amazon Keyspaces resource. You can then activate these user-defined tags so
        that they appear on the Cost Management Console for cost allocation tracking. For more information, see Adding
        tags and labels to Amazon Keyspaces resources in the Amazon Keyspaces Developer Guide. For IAM policy examples
        that show how to control access to Amazon Keyspaces resources based on tags, see Amazon Keyspaces resource
        access based on tags in the Amazon Keyspaces Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes the association of tags from a Amazon Keyspaces resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
