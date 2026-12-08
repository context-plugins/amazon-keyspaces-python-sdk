from .create_keyspace_error import CreateKeyspaceErrorBody, create_keyspace_error_mapper
from .create_table_error import CreateTableErrorBody, create_table_error_mapper
from .create_type_error import CreateTypeErrorBody, create_type_error_mapper
from .delete_keyspace_error import DeleteKeyspaceErrorBody, delete_keyspace_error_mapper
from .delete_table_error import DeleteTableErrorBody, delete_table_error_mapper
from .delete_type_error import DeleteTypeErrorBody, delete_type_error_mapper
from .get_keyspace_error import GetKeyspaceErrorBody, get_keyspace_error_mapper
from .get_records_error import GetRecordsErrorBody, get_records_error_mapper
from .get_shard_iterator_error import GetShardIteratorErrorBody, get_shard_iterator_error_mapper
from .get_stream_error import GetStreamErrorBody, get_stream_error_mapper
from .get_table_auto_scaling_settings_error import (
    GetTableAutoScalingSettingsErrorBody,
    get_table_auto_scaling_settings_error_mapper,
)
from .get_table_error import GetTableErrorBody, get_table_error_mapper
from .get_type_error import GetTypeErrorBody, get_type_error_mapper
from .list_keyspaces_error import ListKeyspacesErrorBody, list_keyspaces_error_mapper
from .list_streams_error import ListStreamsErrorBody, list_streams_error_mapper
from .list_tables_error import ListTablesErrorBody, list_tables_error_mapper
from .list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from .list_types_error import ListTypesErrorBody, list_types_error_mapper
from .restore_table_error import RestoreTableErrorBody, restore_table_error_mapper
from .tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from .untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from .update_keyspace_error import UpdateKeyspaceErrorBody, update_keyspace_error_mapper
from .update_table_error import UpdateTableErrorBody, update_table_error_mapper

__all__ = [
    "CreateKeyspaceErrorBody",
    "CreateTableErrorBody",
    "CreateTypeErrorBody",
    "DeleteKeyspaceErrorBody",
    "DeleteTableErrorBody",
    "DeleteTypeErrorBody",
    "GetKeyspaceErrorBody",
    "GetRecordsErrorBody",
    "GetShardIteratorErrorBody",
    "GetStreamErrorBody",
    "GetTableAutoScalingSettingsErrorBody",
    "GetTableErrorBody",
    "GetTypeErrorBody",
    "ListKeyspacesErrorBody",
    "ListStreamsErrorBody",
    "ListTablesErrorBody",
    "ListTagsForResourceErrorBody",
    "ListTypesErrorBody",
    "RestoreTableErrorBody",
    "TagResourceErrorBody",
    "UntagResourceErrorBody",
    "UpdateKeyspaceErrorBody",
    "UpdateTableErrorBody",
    "create_keyspace_error_mapper",
    "create_table_error_mapper",
    "create_type_error_mapper",
    "delete_keyspace_error_mapper",
    "delete_table_error_mapper",
    "delete_type_error_mapper",
    "get_keyspace_error_mapper",
    "get_records_error_mapper",
    "get_shard_iterator_error_mapper",
    "get_stream_error_mapper",
    "get_table_auto_scaling_settings_error_mapper",
    "get_table_error_mapper",
    "get_type_error_mapper",
    "list_keyspaces_error_mapper",
    "list_streams_error_mapper",
    "list_tables_error_mapper",
    "list_tags_for_resource_error_mapper",
    "list_types_error_mapper",
    "restore_table_error_mapper",
    "tag_resource_error_mapper",
    "untag_resource_error_mapper",
    "update_keyspace_error_mapper",
    "update_table_error_mapper",
]
