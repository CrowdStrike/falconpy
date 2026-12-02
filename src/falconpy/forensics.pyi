"""Type stubs for forensics."""
from typing import Dict, List, Optional, Union
from ._service_class import ServiceClass
from ._result import Result


class Forensics(ServiceClass):

    def get_hec_collection_counts(
        self,
        *,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        sort: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_combined_hec_collections(
        self,
        *,
        ids: Optional[Union[str, List[str]]] = None,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        sort: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_combined_hec_collectors(
        self,
        *,
        ids: Optional[Union[str, List[str]]] = None,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        sort: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_combined_hec_configs(
        self,
        *,
        ids: Optional[Union[str, List[str]]] = None,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        sort: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_combined_hec_templates(
        self,
        *,
        ids: Optional[Union[str, List[str]]] = None,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        sort: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def validate_hec_collection(
        self,
        *,
        collection: Optional[dict] = None,
        platform: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_hec_collections(
        self,
        *,
        ids: Optional[Union[str, List[str]]] = None,
        platform: Optional[str] = None,
        aids: Optional[Union[str, List[str]]] = None,
        ffcids: Optional[Union[str, List[str]]] = None,
        states: Optional[Union[str, List[str]]] = None,
        sort: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def update_hec_collections(
        self,
        *,
        aids: Optional[list] = None,
        collection_tag: Optional[str] = None,
        config_id: Optional[str] = None,
        deadline: Optional[str] = None,
        ffcids: Optional[list] = None,
        id: Optional[str] = None,
        platform: Optional[str] = None,
        priority: Optional[int] = None,
        self_destruct: Optional[bool] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def create_hec_collections(
        self,
        *,
        aids: Optional[list] = None,
        collection_tag: Optional[str] = None,
        config_id: Optional[str] = None,
        deadline: Optional[str] = None,
        ffcids: Optional[list] = None,
        id: Optional[str] = None,
        platform: Optional[str] = None,
        priority: Optional[int] = None,
        self_destruct: Optional[bool] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def delete_hec_collections(
        self,
        *args: Union[str, List[str]],
        ids: Optional[Union[str, List[str]]] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def deploy_hec_collector(
        self,
        *,
        aids: Optional[list] = None,
        no_proxy: Optional[bool] = None,
        proxy_host: Optional[str] = None,
        proxy_port: Optional[int] = None,
        queue_offline: Optional[bool] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def shutdown_hec_collectors(
        self,
        *,
        aids: Optional[list] = None,
        ffcids: Optional[list] = None,
        force: Optional[bool] = None,
        platform: Optional[str] = None,
        self_destruct: Optional[bool] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_hec_collectors(
        self,
        *,
        ids: Optional[Union[str, List[str]]] = None,
        platform: Optional[str] = None,
        sort: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def download_hec_config(
        self,
        *,
        id: Optional[str] = None,
        collection_tag: Optional[str] = None,
        self_destruct: Optional[bool] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def validate_hec_config(
        self,
        *,
        collections: Optional[list] = None,
        description: Optional[str] = None,
        id: Optional[str] = None,
        is_default: Optional[bool] = None,
        name: Optional[str] = None,
        platform: Optional[str] = None,
        tag: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_hec_configs(
        self,
        *args: Union[str, List[str]],
        ids: Optional[Union[str, List[str]]] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def upsert_hec_config(
        self,
        *,
        collections: Optional[list] = None,
        description: Optional[str] = None,
        id: Optional[str] = None,
        is_default: Optional[bool] = None,
        name: Optional[str] = None,
        platform: Optional[str] = None,
        tag: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def create_hec_config(
        self,
        *,
        collections: Optional[list] = None,
        description: Optional[str] = None,
        id: Optional[str] = None,
        is_default: Optional[bool] = None,
        name: Optional[str] = None,
        platform: Optional[str] = None,
        tag: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def delete_hec_config(
        self,
        *args: Union[str, List[str]],
        ids: Optional[Union[str, List[str]]] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_hec_templates(
        self,
        *args: Union[str, List[str]],
        ids: Optional[Union[str, List[str]]] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def search_hec_collections(
        self,
        *,
        platform: Optional[str] = None,
        states: Optional[Union[str, List[str]]] = None,
        aids: Optional[Union[str, List[str]]] = None,
        ffcids: Optional[Union[str, List[str]]] = None,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        sort: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def search_hec_collectors(
        self,
        *,
        platform: Optional[str] = None,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        sort: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def search_hec_configs(
        self,
        *,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        sort: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def search_hec_templates(
        self,
        *,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        sort: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    GetCollectionCountsByV1 = get_hec_collection_counts
    GetCombinedCollectionsV1 = get_combined_hec_collections
    GetCombinedCollectorsV1 = get_combined_hec_collectors
    GetCombinedConfigsV1 = get_combined_hec_configs
    GetCombinedTemplatesV1 = get_combined_hec_templates
    ValidateCollectionV1 = validate_hec_collection
    GetCollectionsV1 = get_hec_collections
    PutCollectionsV1 = update_hec_collections
    PostCollectionsV1 = create_hec_collections
    DeleteCollectionsV1 = delete_hec_collections
    PostDeployV1 = deploy_hec_collector
    PostCollectorsV1 = shutdown_hec_collectors
    GetCollectorsV1 = get_hec_collectors
    GetConfigDownloadV1 = download_hec_config
    ValidateConfigV1 = validate_hec_config
    GetConfigsV1 = get_hec_configs
    PutConfigsV1 = upsert_hec_config
    PostConfigsV1 = create_hec_config
    DeleteConfigsV1 = delete_hec_config
    GetTemplatesV1 = get_hec_templates
    SearchCollectionsV1 = search_hec_collections
    SearchCollectorsV1 = search_hec_collectors
    SearchConfigsV1 = search_hec_configs
    SearchTemplatesV1 = search_hec_templates
