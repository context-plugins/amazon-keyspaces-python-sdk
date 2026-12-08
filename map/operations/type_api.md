<!-- Generated file — do not edit; regenerated with the SDK. -->

# TypeApi — operations

Accessor: `client.type_api` · Source: `amazon_keyspaces/apis/type_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.type_api.create_type

- **Route**: `POST /#CreateType`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_type(x_amz_target: XAmzTargetAmazonKeyspacesTypeApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTypeErrorBody]`
- **Error**: `CreateTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonKeyspacesTypeApiOrStr` | `amazon_keyspaces/models/enums/x_amz_target_amazon_keyspaces_type_api.py` |
| `CreateTypeErrorBody` | `amazon_keyspaces/errors/create_type_error.py` |

### client.type_api.delete_type

- **Route**: `POST /#DeleteType`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_type(x_amz_target: XAmzTargetDeleteTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTypeErrorBody]`
- **Error**: `DeleteTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTypeOrStr` | `amazon_keyspaces/models/enums/x_amz_target_delete_type.py` |
| `DeleteTypeErrorBody` | `amazon_keyspaces/errors/delete_type_error.py` |

### client.type_api.get_type

- **Route**: `POST /#GetType`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_type(x_amz_target: XAmzTargetGetTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTypeErrorBody]`
- **Error**: `GetTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTypeOrStr` | `amazon_keyspaces/models/enums/x_amz_target_get_type.py` |
| `GetTypeErrorBody` | `amazon_keyspaces/errors/get_type_error.py` |

### client.type_api.list_types

- **Route**: `POST /#ListTypes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_types(x_amz_target: XAmzTargetListTypesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTypesErrorBody]`
- **Error**: `ListTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTypesOrStr` | `amazon_keyspaces/models/enums/x_amz_target_list_types.py` |
| `ListTypesErrorBody` | `amazon_keyspaces/errors/list_types_error.py` |

