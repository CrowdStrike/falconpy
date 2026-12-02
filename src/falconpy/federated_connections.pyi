"""Type stubs for federated_connections."""
from typing import Dict, List, Optional, Union
from ._service_class import ServiceClass
from ._result import Result


class FederatedConnections(ServiceClass):

    def post_federated_connections_config(
        self,
        *,
        cluster_url: Optional[str] = None,
        connection_id: Optional[str] = None,
        view_token: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def delete_federated_connections_config(
        self,
        *,
        connection_id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def patch_federated_connections_config(
        self,
        *,
        connection_id: Optional[str] = None,
        cluster_url: Optional[str] = None,
        view_token: Optional[str] = None,
        body: Optional[dict] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def create_federated_connection(
        self,
        *,
        appID: Optional[str] = None,
        connection_description: Optional[str] = None,
        connection_name: Optional[str] = None,
        custom: Optional[dict] = None,
        enable_parser_selection: Optional[bool] = None,
        is_host_enrichment_enabled: Optional[bool] = None,
        is_user_enrichment_enabled: Optional[bool] = None,
        selected_ingest_sources: Optional[Union[str, List[str]]] = None,
        selected_parser: Optional[str] = None,
        selected_plugin_config_id: Optional[str] = None,
        selected_timezone: Optional[str] = None,
        selected_vendor_name: Optional[str] = None,
        selected_vendor_product_name: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def delete_federated_connection(
        self,
        *args: Union[str, List[str]],
        id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_federated_connections(
        self,
        *args: Union[str, List[str]],
        ids: Optional[Union[str, List[str]]] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def query_federated_connections(
        self,
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
        sort: Optional[str] = None,
        filter: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def update_federated_connection(
        self,
        *,
        id: Optional[str] = None,
        appID: Optional[str] = None,
        connection_description: Optional[str] = None,
        connection_name: Optional[str] = None,
        custom: Optional[dict] = None,
        enable_parser_selection: Optional[bool] = None,
        is_host_enrichment_enabled: Optional[bool] = None,
        is_user_enrichment_enabled: Optional[bool] = None,
        selected_ingest_sources: Optional[Union[str, List[str]]] = None,
        selected_parser: Optional[str] = None,
        selected_plugin_config_id: Optional[str] = None,
        selected_timezone: Optional[str] = None,
        selected_vendor_name: Optional[str] = None,
        selected_vendor_product_name: Optional[str] = None,
        body: Optional[dict] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    CreateFederatedConnection = create_federated_connection
    DeleteFederatedConnectionByID = delete_federated_connection
    GetFederatedConnectionsByIDs = get_federated_connections
    PostFederatedConnectionsConfig = post_federated_connections_config
    DeleteFederatedConnectionsConfig = delete_federated_connections_config
    PatchFederatedConnectionsConfig = patch_federated_connections_config
    QueryFederatedConnectionIDs = query_federated_connections
    UpdateFederatedConnection = update_federated_connection
