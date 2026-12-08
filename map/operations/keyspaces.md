<!-- Generated file — do not edit; regenerated with the SDK. -->

# Keyspaces — operations

Accessor: `client.keyspaces` · Source: `amazon_keyspaces/apis/keyspaces.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.keyspaces.create_keyspace

- **Route**: `POST /#CreateKeyspace`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_keyspace(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateKeyspaceErrorBody]`
- **Error**: `CreateKeyspaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_keyspaces/models/enums/x_amz_target.py` |
| `CreateKeyspaceErrorBody` | `amazon_keyspaces/errors/create_keyspace_error.py` |

### client.keyspaces.delete_keyspace

- **Route**: `POST /#DeleteKeyspace`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_keyspace(x_amz_target: XAmzTargetDeleteKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteKeyspaceErrorBody]`
- **Error**: `DeleteKeyspaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteKeyspaceOrStr` | `amazon_keyspaces/models/enums/x_amz_target_delete_keyspace.py` |
| `DeleteKeyspaceErrorBody` | `amazon_keyspaces/errors/delete_keyspace_error.py` |

### client.keyspaces.get_keyspace

- **Route**: `POST /#GetKeyspace`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_keyspace(x_amz_target: XAmzTargetGetKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetKeyspaceErrorBody]`
- **Error**: `GetKeyspaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetKeyspaceOrStr` | `amazon_keyspaces/models/enums/x_amz_target_get_keyspace.py` |
| `GetKeyspaceErrorBody` | `amazon_keyspaces/errors/get_keyspace_error.py` |

### client.keyspaces.list_keyspaces

- **Route**: `POST /#ListKeyspaces`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_keyspaces(x_amz_target: XAmzTargetListKeyspacesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListKeyspacesErrorBody]`
- **Error**: `ListKeyspacesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListKeyspacesOrStr` | `amazon_keyspaces/models/enums/x_amz_target_list_keyspaces.py` |
| `ListKeyspacesErrorBody` | `amazon_keyspaces/errors/list_keyspaces_error.py` |

### client.keyspaces.update_keyspace

- **Route**: `POST /#UpdateKeyspace`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_keyspace(x_amz_target: XAmzTargetUpdateKeyspaceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateKeyspaceErrorBody]`
- **Error**: `UpdateKeyspaceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateKeyspaceOrStr` | `amazon_keyspaces/models/enums/x_amz_target_update_keyspace.py` |
| `UpdateKeyspaceErrorBody` | `amazon_keyspaces/errors/update_keyspace_error.py` |

