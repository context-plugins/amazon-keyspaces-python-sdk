<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tables — operations

Accessor: `client.tables` · Source: `amazon_keyspaces/apis/tables.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tables.create_table

- **Route**: `POST /#CreateTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_table(x_amz_target: XAmzTargetAmazonKeyspacesTablesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTableErrorBody]`
- **Error**: `CreateTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonKeyspacesTablesApiOrStr` | `amazon_keyspaces/models/enums/x_amz_target_amazon_keyspaces_tables_api.py` |
| `CreateTableErrorBody` | `amazon_keyspaces/errors/create_table_error.py` |

### client.tables.delete_table

- **Route**: `POST /#DeleteTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_table(x_amz_target: XAmzTargetDeleteTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTableErrorBody]`
- **Error**: `DeleteTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTableOrStr` | `amazon_keyspaces/models/enums/x_amz_target_delete_table.py` |
| `DeleteTableErrorBody` | `amazon_keyspaces/errors/delete_table_error.py` |

### client.tables.get_table

- **Route**: `POST /#GetTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_table(x_amz_target: XAmzTargetGetTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTableErrorBody]`
- **Error**: `GetTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTableOrStr` | `amazon_keyspaces/models/enums/x_amz_target_get_table.py` |
| `GetTableErrorBody` | `amazon_keyspaces/errors/get_table_error.py` |

### client.tables.list_tables

- **Route**: `POST /#ListTables`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tables(x_amz_target: XAmzTargetListTablesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTablesErrorBody]`
- **Error**: `ListTablesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTablesOrStr` | `amazon_keyspaces/models/enums/x_amz_target_list_tables.py` |
| `ListTablesErrorBody` | `amazon_keyspaces/errors/list_tables_error.py` |

### client.tables.restore_table

- **Route**: `POST /#RestoreTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def restore_table(x_amz_target: XAmzTargetRestoreTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RestoreTableErrorBody]`
- **Error**: `RestoreTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRestoreTableOrStr` | `amazon_keyspaces/models/enums/x_amz_target_restore_table.py` |
| `RestoreTableErrorBody` | `amazon_keyspaces/errors/restore_table_error.py` |

### client.tables.update_table

- **Route**: `POST /#UpdateTable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_table(x_amz_target: XAmzTargetUpdateTableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTableErrorBody]`
- **Error**: `UpdateTableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTableOrStr` | `amazon_keyspaces/models/enums/x_amz_target_update_table.py` |
| `UpdateTableErrorBody` | `amazon_keyspaces/errors/update_table_error.py` |

