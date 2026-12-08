<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_keyspaces/apis/operations.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.get_records

- **Route**: `POST /#GetRecords`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_records(x_amz_target: XAmzTargetGetRecordsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRecordsErrorBody]`
- **Error**: `GetRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRecordsOrStr` | `amazon_keyspaces/models/enums/x_amz_target_get_records.py` |
| `GetRecordsErrorBody` | `amazon_keyspaces/errors/get_records_error.py` |

### client.operations.get_shard_iterator

- **Route**: `POST /#GetShardIterator`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_shard_iterator(x_amz_target: XAmzTargetGetShardIteratorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetShardIteratorErrorBody]`
- **Error**: `GetShardIteratorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetShardIteratorOrStr` | `amazon_keyspaces/models/enums/x_amz_target_get_shard_iterator.py` |
| `GetShardIteratorErrorBody` | `amazon_keyspaces/errors/get_shard_iterator_error.py` |

### client.operations.get_stream

- **Route**: `POST /#GetStream`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_stream(x_amz_target: XAmzTargetGetStreamOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetStreamErrorBody]`
- **Error**: `GetStreamErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetStreamOrStr` | `amazon_keyspaces/models/enums/x_amz_target_get_stream.py` |
| `GetStreamErrorBody` | `amazon_keyspaces/errors/get_stream_error.py` |

### client.operations.get_table_auto_scaling_settings

- **Route**: `POST /#GetTableAutoScalingSettings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_table_auto_scaling_settings(x_amz_target: XAmzTargetAmazonKeyspacesOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTableAutoScalingSettingsErrorBody]`
- **Error**: `GetTableAutoScalingSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonKeyspacesOperationsApiOrStr` | `amazon_keyspaces/models/enums/x_amz_target_amazon_keyspaces_operations_api.py` |
| `GetTableAutoScalingSettingsErrorBody` | `amazon_keyspaces/errors/get_table_auto_scaling_settings_error.py` |

### client.operations.list_streams

- **Route**: `POST /#ListStreams`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_streams(x_amz_target: XAmzTargetListStreamsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStreamsErrorBody]`
- **Error**: `ListStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListStreamsOrStr` | `amazon_keyspaces/models/enums/x_amz_target_list_streams.py` |
| `ListStreamsErrorBody` | `amazon_keyspaces/errors/list_streams_error.py` |

### client.operations.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_keyspaces/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_keyspaces/errors/list_tags_for_resource_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_keyspaces/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_keyspaces/errors/tag_resource_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_keyspaces/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_keyspaces/errors/untag_resource_error.py` |

