# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonKeyspacesClient](amazon_keyspaces/client.py)

## Keyspaces

> Source: [Keyspaces](amazon_keyspaces/apis/keyspaces.py)

<details>
<summary><code>def create_keyspace(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateKeyspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The CreateKeyspace operation adds a new keyspace to your account. In an Amazon Web Services account, keyspace names must be unique within each Region. CreateKeyspace is an asynchronous operation. You can monitor the creation status of the new keyspace by using the GetKeyspace operation. For more information, see Create a keyspace in the Amazon Keyspaces Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keyspaces.with_raw_response.create_keyspace(XAmzTarget.KEYSPACES_SERVICE_CREATE_KEYSPACE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateKeyspaceErrorBody
```

**Async**

```python
result = await async_client.keyspaces.with_raw_response.create_keyspace(XAmzTarget.KEYSPACES_SERVICE_CREATE_KEYSPACE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateKeyspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_keyspaces/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [CreateKeyspaceErrorBody](amazon_keyspaces/errors/create_keyspace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateKeyspaceErrorBody](amazon_keyspaces/errors/create_keyspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_keyspace(x_amz_target: XAmzTargetDeleteKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteKeyspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The DeleteKeyspace operation deletes a keyspace and all of its tables.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keyspaces.with_raw_response.delete_keyspace(XAmzTargetDeleteKeyspace.KEYSPACES_SERVICE_DELETE_KEYSPACE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteKeyspaceErrorBody
```

**Async**

```python
result = await async_client.keyspaces.with_raw_response.delete_keyspace(
    XAmzTargetDeleteKeyspace.KEYSPACES_SERVICE_DELETE_KEYSPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteKeyspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteKeyspaceOrStr](amazon_keyspaces/models/enums/x_amz_target_delete_keyspace.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [DeleteKeyspaceErrorBody](amazon_keyspaces/errors/delete_keyspace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteKeyspaceErrorBody](amazon_keyspaces/errors/delete_keyspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_keyspace(x_amz_target: XAmzTargetGetKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetKeyspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the name of the specified keyspace, the Amazon Resource Name (ARN), the replication strategy, the Amazon Web Services Regions of a multi-Region keyspace, and the status of newly added Regions after an UpdateKeyspace operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keyspaces.with_raw_response.get_keyspace(XAmzTargetGetKeyspace.KEYSPACES_SERVICE_GET_KEYSPACE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyspaceErrorBody
```

**Async**

```python
result = await async_client.keyspaces.with_raw_response.get_keyspace(
    XAmzTargetGetKeyspace.KEYSPACES_SERVICE_GET_KEYSPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKeyspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetKeyspaceOrStr](amazon_keyspaces/models/enums/x_amz_target_get_keyspace.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [GetKeyspaceErrorBody](amazon_keyspaces/errors/get_keyspace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetKeyspaceErrorBody](amazon_keyspaces/errors/get_keyspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_keyspaces(x_amz_target: XAmzTargetListKeyspacesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListKeyspacesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The ListKeyspaces operation returns a list of keyspaces.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keyspaces.with_raw_response.list_keyspaces(XAmzTargetListKeyspaces.KEYSPACES_SERVICE_LIST_KEYSPACES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeyspacesErrorBody
```

**Async**

```python
result = await async_client.keyspaces.with_raw_response.list_keyspaces(
    XAmzTargetListKeyspaces.KEYSPACES_SERVICE_LIST_KEYSPACES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListKeyspacesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListKeyspacesOrStr](amazon_keyspaces/models/enums/x_amz_target_list_keyspaces.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [ListKeyspacesErrorBody](amazon_keyspaces/errors/list_keyspaces_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListKeyspacesErrorBody](amazon_keyspaces/errors/list_keyspaces_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_keyspace(x_amz_target: XAmzTargetUpdateKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateKeyspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a new Amazon Web Services Region to the keyspace. You can add a new Region to a keyspace that is either a single or a multi-Region keyspace. Amazon Keyspaces is going to replicate all tables in the keyspace to the new Region. To successfully replicate all tables to the new Region, they must use client-side timestamps for conflict resolution. To enable client-side timestamps, specify clientSideTimestamps.status = enabled when invoking the API. For more information about client-side timestamps, see Client-side timestamps in Amazon Keyspaces in the Amazon Keyspaces Developer Guide. To add a Region to a keyspace using the UpdateKeyspace API, the IAM principal needs permissions for the following IAM actions: cassandra:Alter cassandra:AlterMultiRegionResource cassandra:Create cassandra:CreateMultiRegionResource cassandra:Select cassandra:SelectMultiRegionResource cassandra:Modify cassandra:ModifyMultiRegionResource If the keyspace contains a table that is configured in provisioned mode with auto scaling enabled, the following additional IAM actions need to be allowed. application-autoscaling:RegisterScalableTarget application-autoscaling:DeregisterScalableTarget application-autoscal

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.keyspaces.with_raw_response.update_keyspace(XAmzTargetUpdateKeyspace.KEYSPACES_SERVICE_UPDATE_KEYSPACE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateKeyspaceErrorBody
```

**Async**

```python
result = await async_client.keyspaces.with_raw_response.update_keyspace(
    XAmzTargetUpdateKeyspace.KEYSPACES_SERVICE_UPDATE_KEYSPACE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateKeyspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateKeyspaceOrStr](amazon_keyspaces/models/enums/x_amz_target_update_keyspace.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [UpdateKeyspaceErrorBody](amazon_keyspaces/errors/update_keyspace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateKeyspaceErrorBody](amazon_keyspaces/errors/update_keyspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_keyspaces/apis/operations.py)

<details>
<summary><code>def get_records(x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves data records from a specified shard in an Amazon Keyspaces data stream. This operation returns a collection of data records from the shard, including the primary key columns and information about modifications made to the captured table data. Each record represents a single data modification in the Amazon Keyspaces table and includes metadata about when the change occurred.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_records(XAmzTargetGetRecords.KEYSPACES_STREAMS_GET_RECORDS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecordsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_records(XAmzTargetGetRecords.KEYSPACES_STREAMS_GET_RECORDS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRecordsOrStr](amazon_keyspaces/models/enums/x_amz_target_get_records.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [GetRecordsErrorBody](amazon_keyspaces/errors/get_records_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRecordsErrorBody](amazon_keyspaces/errors/get_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_shard_iterator(x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetShardIteratorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a shard iterator that serves as a bookmark for reading data from a specific position in an Amazon Keyspaces data stream's shard. The shard iterator specifies the shard position from which to start reading data records sequentially. You can specify whether to begin reading at the latest record, the oldest record, or at a particular sequence number within the shard.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_shard_iterator(
    XAmzTargetGetShardIterator.KEYSPACES_STREAMS_GET_SHARD_ITERATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetShardIteratorErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_shard_iterator(
    XAmzTargetGetShardIterator.KEYSPACES_STREAMS_GET_SHARD_ITERATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetShardIteratorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetShardIteratorOrStr](amazon_keyspaces/models/enums/x_amz_target_get_shard_iterator.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [GetShardIteratorErrorBody](amazon_keyspaces/errors/get_shard_iterator_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetShardIteratorErrorBody](amazon_keyspaces/errors/get_shard_iterator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stream(x_amz_target: XAmzTargetGetStreamOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about a specific data capture stream for an Amazon Keyspaces table. The information includes the stream's Amazon Resource Name (ARN), creation time, current status, retention period, shard composition, and associated table details. This operation helps you monitor and manage the configuration of your Amazon Keyspaces data streams.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_stream(XAmzTargetGetStream.KEYSPACES_STREAMS_GET_STREAM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_stream(XAmzTargetGetStream.KEYSPACES_STREAMS_GET_STREAM)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetStreamOrStr](amazon_keyspaces/models/enums/x_amz_target_get_stream.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [GetStreamErrorBody](amazon_keyspaces/errors/get_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetStreamErrorBody](amazon_keyspaces/errors/get_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_table_auto_scaling_settings(x_amz_target: XAmzTargetAmazonKeyspacesOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTableAutoScalingSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns auto scaling related settings of the specified table in JSON format. If the table is a multi-Region table, the Amazon Web Services Region specific auto scaling settings of the table are included. Amazon Keyspaces auto scaling helps you provision throughput capacity for variable workloads efficiently by increasing and decreasing your table's read and write capacity automatically in response to application traffic. For more information, see Managing throughput capacity automatically with Amazon Keyspaces auto scaling in the Amazon Keyspaces Developer Guide. GetTableAutoScalingSettings can't be used as an action in an IAM policy. To define permissions for GetTableAutoScalingSettings, you must allow the following two actions in the IAM policy statement's Action element: application-autoscaling:DescribeScalableTargets application-autoscaling:DescribeScalingPolicies

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_table_auto_scaling_settings(
    XAmzTargetAmazonKeyspacesOperationsApi.KEYSPACES_SERVICE_GET_TABLE_AUTO_SCALING_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTableAutoScalingSettingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_table_auto_scaling_settings(
    XAmzTargetAmazonKeyspacesOperationsApi.KEYSPACES_SERVICE_GET_TABLE_AUTO_SCALING_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTableAutoScalingSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonKeyspacesOperationsApiOrStr](amazon_keyspaces/models/enums/x_amz_target_amazon_keyspaces_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [GetTableAutoScalingSettingsErrorBody](amazon_keyspaces/errors/get_table_auto_scaling_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTableAutoScalingSettingsErrorBody](amazon_keyspaces/errors/get_table_auto_scaling_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_streams(x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListStreamsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all data capture streams associated with your Amazon Keyspaces account or for a specific keyspace or table. The response includes information such as stream ARNs, table associations, creation timestamps, and current status. This operation helps you discover and manage all active data streams in your Amazon Keyspaces environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_streams(XAmzTargetListStreams.KEYSPACES_STREAMS_LIST_STREAMS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_streams(
    XAmzTargetListStreams.KEYSPACES_STREAMS_LIST_STREAMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListStreamsOrStr](amazon_keyspaces/models/enums/x_amz_target_list_streams.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [ListStreamsErrorBody](amazon_keyspaces/errors/list_streams_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListStreamsErrorBody](amazon_keyspaces/errors/list_streams_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all tags associated with the specified Amazon Keyspaces resource. To read keyspace metadata using ListTagsForResource, the IAM principal needs Select action permissions for the specified resource and the system keyspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.KEYSPACES_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.KEYSPACES_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_keyspaces/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_keyspaces/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_keyspaces/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a set of tags with a Amazon Keyspaces resource. You can then activate these user-defined tags so that they appear on the Cost Management Console for cost allocation tracking. For more information, see Adding tags and labels to Amazon Keyspaces resources in the Amazon Keyspaces Developer Guide. For IAM policy examples that show how to control access to Amazon Keyspaces resources based on tags, see Amazon Keyspaces resource access based on tags in the Amazon Keyspaces Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(XAmzTargetTagResource.KEYSPACES_SERVICE_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.KEYSPACES_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_keyspaces/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [TagResourceErrorBody](amazon_keyspaces/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_keyspaces/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the association of tags from a Amazon Keyspaces resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(XAmzTargetUntagResource.KEYSPACES_SERVICE_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.KEYSPACES_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_keyspaces/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_keyspaces/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_keyspaces/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tables

> Source: [Tables](amazon_keyspaces/apis/tables.py)

<details>
<summary><code>def create_table(x_amz_target: XAmzTargetAmazonKeyspacesTablesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The CreateTable operation adds a new table to the specified keyspace. Within a keyspace, table names must be unique. CreateTable is an asynchronous operation. When the request is received, the status of the table is set to CREATING. You can monitor the creation status of the new table by using the GetTable operation, which returns the current status of the table. You can start using a table when the status is ACTIVE. For more information, see Create a table in the Amazon Keyspaces Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.create_table(XAmzTargetAmazonKeyspacesTablesApi.KEYSPACES_SERVICE_CREATE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTableErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.create_table(
    XAmzTargetAmazonKeyspacesTablesApi.KEYSPACES_SERVICE_CREATE_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonKeyspacesTablesApiOrStr](amazon_keyspaces/models/enums/x_amz_target_amazon_keyspaces_tables_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [CreateTableErrorBody](amazon_keyspaces/errors/create_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTableErrorBody](amazon_keyspaces/errors/create_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_table(x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The DeleteTable operation deletes a table and all of its data. After a DeleteTable request is received, the specified table is in the DELETING state until Amazon Keyspaces completes the deletion. If the table is in the ACTIVE state, you can delete it. If a table is either in the CREATING or UPDATING states, then Amazon Keyspaces returns a ResourceInUseException. If the specified table does not exist, Amazon Keyspaces returns a ResourceNotFoundException. If the table is already in the DELETING state, no error is returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.delete_table(XAmzTargetDeleteTable.KEYSPACES_SERVICE_DELETE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTableErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.delete_table(XAmzTargetDeleteTable.KEYSPACES_SERVICE_DELETE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTableOrStr](amazon_keyspaces/models/enums/x_amz_target_delete_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [DeleteTableErrorBody](amazon_keyspaces/errors/delete_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTableErrorBody](amazon_keyspaces/errors/delete_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_table(x_amz_target: XAmzTargetGetTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the table, including the table's name and current status, the keyspace name, configuration settings, and metadata. To read table metadata using GetTable, the IAM principal needs Select action permissions for the table and the system keyspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.get_table(XAmzTargetGetTable.KEYSPACES_SERVICE_GET_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTableErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.get_table(XAmzTargetGetTable.KEYSPACES_SERVICE_GET_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTableOrStr](amazon_keyspaces/models/enums/x_amz_target_get_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [GetTableErrorBody](amazon_keyspaces/errors/get_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTableErrorBody](amazon_keyspaces/errors/get_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tables(x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTablesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The ListTables operation returns a list of tables for a specified keyspace. To read keyspace metadata using ListTables, the IAM principal needs Select action permissions for the system keyspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.list_tables(XAmzTargetListTables.KEYSPACES_SERVICE_LIST_TABLES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTablesErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.list_tables(XAmzTargetListTables.KEYSPACES_SERVICE_LIST_TABLES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTablesOrStr](amazon_keyspaces/models/enums/x_amz_target_list_tables.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [ListTablesErrorBody](amazon_keyspaces/errors/list_tables_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTablesErrorBody](amazon_keyspaces/errors/list_tables_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def restore_table(x_amz_target: XAmzTargetRestoreTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RestoreTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Restores the table to the specified point in time within the earliest_restorable_timestamp and the current time. For more information about restore points, see Time window for PITR continuous backups in the Amazon Keyspaces Developer Guide. Any number of users can execute up to 4 concurrent restores (any type of restore) in a given account. When you restore using point in time recovery, Amazon Keyspaces restores your source table's schema and data to the state based on the selected timestamp (day:hour:minute:second) to a new table. The Time to Live (TTL) settings are also restored to the state based on the selected timestamp. In addition to the table's schema, data, and TTL settings, RestoreTable restores the capacity mode, auto scaling settings, encryption settings, and point-in-time recovery settings from the source table. Unlike the table's schema data and TTL settings, which are restored based on the selected timestamp, these settings are always restored based on the table's settings as of the current time or when the table was deleted. You can also overwrite these settings during restore: Read/write capacity mode Provisioned throughput capacity units Auto scaling settings Poin

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.restore_table(XAmzTargetRestoreTable.KEYSPACES_SERVICE_RESTORE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTableErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.restore_table(
    XAmzTargetRestoreTable.KEYSPACES_SERVICE_RESTORE_TABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RestoreTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRestoreTableOrStr](amazon_keyspaces/models/enums/x_amz_target_restore_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [RestoreTableErrorBody](amazon_keyspaces/errors/restore_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RestoreTableErrorBody](amazon_keyspaces/errors/restore_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_table(x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds new columns to the table or updates one of the table's settings, for example capacity mode, auto scaling, encryption, point-in-time recovery, or ttl settings. Note that you can only update one specific table setting per update operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tables.with_raw_response.update_table(XAmzTargetUpdateTable.KEYSPACES_SERVICE_UPDATE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTableErrorBody
```

**Async**

```python
result = await async_client.tables.with_raw_response.update_table(XAmzTargetUpdateTable.KEYSPACES_SERVICE_UPDATE_TABLE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTableOrStr](amazon_keyspaces/models/enums/x_amz_target_update_table.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [UpdateTableErrorBody](amazon_keyspaces/errors/update_table_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTableErrorBody](amazon_keyspaces/errors/update_table_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TypeApi

> Source: [TypeApi](amazon_keyspaces/apis/type_api.py)

<details>
<summary><code>def create_type(x_amz_target: XAmzTargetAmazonKeyspacesTypeApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The CreateType operation creates a new user-defined type in the specified keyspace. To configure the required permissions, see Permissions to create a UDT in the Amazon Keyspaces Developer Guide. For more information, see User-defined types (UDTs) in the Amazon Keyspaces Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.type_api.with_raw_response.create_type(XAmzTargetAmazonKeyspacesTypeApi.KEYSPACES_SERVICE_CREATE_TYPE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTypeErrorBody
```

**Async**

```python
result = await async_client.type_api.with_raw_response.create_type(
    XAmzTargetAmazonKeyspacesTypeApi.KEYSPACES_SERVICE_CREATE_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonKeyspacesTypeApiOrStr](amazon_keyspaces/models/enums/x_amz_target_amazon_keyspaces_type_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [CreateTypeErrorBody](amazon_keyspaces/errors/create_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTypeErrorBody](amazon_keyspaces/errors/create_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_type(x_amz_target: XAmzTargetDeleteTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The DeleteType operation deletes a user-defined type (UDT). You can only delete a type that is not used in a table or another UDT. To configure the required permissions, see Permissions to delete a UDT in the Amazon Keyspaces Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.type_api.with_raw_response.delete_type(XAmzTargetDeleteType.KEYSPACES_SERVICE_DELETE_TYPE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTypeErrorBody
```

**Async**

```python
result = await async_client.type_api.with_raw_response.delete_type(XAmzTargetDeleteType.KEYSPACES_SERVICE_DELETE_TYPE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTypeOrStr](amazon_keyspaces/models/enums/x_amz_target_delete_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [DeleteTypeErrorBody](amazon_keyspaces/errors/delete_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTypeErrorBody](amazon_keyspaces/errors/delete_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_type(x_amz_target: XAmzTargetGetTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The GetType operation returns information about the type, for example the field definitions, the timestamp when the type was last modified, the level of nesting, the status, and details about if the type is used in other types and tables. To read keyspace metadata using GetType, the IAM principal needs Select action permissions for the system keyspace. To configure the required permissions, see Permissions to view a UDT in the Amazon Keyspaces Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.type_api.with_raw_response.get_type(XAmzTargetGetType.KEYSPACES_SERVICE_GET_TYPE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTypeErrorBody
```

**Async**

```python
result = await async_client.type_api.with_raw_response.get_type(XAmzTargetGetType.KEYSPACES_SERVICE_GET_TYPE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTypeOrStr](amazon_keyspaces/models/enums/x_amz_target_get_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [GetTypeErrorBody](amazon_keyspaces/errors/get_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTypeErrorBody](amazon_keyspaces/errors/get_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_types(x_amz_target: XAmzTargetListTypesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The ListTypes operation returns a list of types for a specified keyspace. To read keyspace metadata using ListTypes, the IAM principal needs Select action permissions for the system keyspace. To configure the required permissions, see Permissions to view a UDT in the Amazon Keyspaces Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.type_api.with_raw_response.list_types(XAmzTargetListTypes.KEYSPACES_SERVICE_LIST_TYPES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTypesErrorBody
```

**Async**

```python
result = await async_client.type_api.with_raw_response.list_types(XAmzTargetListTypes.KEYSPACES_SERVICE_LIST_TYPES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTypesOrStr](amazon_keyspaces/models/enums/x_amz_target_list_types.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_keyspaces/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_keyspaces/core/results.py)&#91;None, [ListTypesErrorBody](amazon_keyspaces/errors/list_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTypesErrorBody](amazon_keyspaces/errors/list_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 500 | <code>[RawError](amazon_keyspaces/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_keyspaces/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

