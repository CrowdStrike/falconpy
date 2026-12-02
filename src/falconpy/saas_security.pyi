"""Type stubs for saas_security."""
from typing import Dict, List, Optional, Union
from ._service_class import ServiceClass
from ._result import Result


class SaasSecurity(ServiceClass):

    def get_metrics(
        self,
        *,
        status: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        integration_id: Optional[str] = None,
        impact: Optional[str] = None,
        compliance: Optional[bool] = None,
        check_type: Optional[str] = None,
        check_tags: Optional[str] = None,
        business_owner: Optional[str] = None,
        org_domain: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_alerts(
        self,
        *,
        id: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        last_id: Optional[str] = None,
        type: Optional[str] = None,
        integration_id: Optional[str] = None,
        from_date: Optional[str] = None,
        to_date: Optional[str] = None,
        ascending: Optional[bool] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_application_users(
        self,
        *args: Union[str, List[str]],
        item_id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_application_inventory(
        self,
        *,
        type: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        status: Optional[str] = None,
        access_level: Optional[str] = None,
        scopes: Optional[str] = None,
        users: Optional[str] = None,
        groups: Optional[str] = None,
        last_activity: Optional[str] = None,
        integration_id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_security_check(
        self,
        *,
        id: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def dismiss_affected_entity(
        self,
        *,
        id: Optional[str] = None,
        duration_in_days: Optional[int] = None,
        entities: Optional[str] = None,
        reason: Optional[str] = None,
        body: Optional[dict] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def dismiss_security_check(
        self,
        *,
        id: Optional[str] = None,
        duration_in_days: Optional[int] = None,
        reason: Optional[str] = None,
        body: Optional[dict] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_security_checks(
        self,
        *,
        id: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        status: Optional[str] = None,
        integration_id: Optional[str] = None,
        impact: Optional[str] = None,
        compliance: Optional[bool] = None,
        check_type: Optional[str] = None,
        check_tags: Optional[str] = None,
        business_owner: Optional[str] = None,
        org_domain: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_security_check_compliance(
        self,
        *args: Union[str, List[str]],
        id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def complete_integration_upload(
        self,
        *args: Union[str, List[str]],
        id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def reset_integration_builder(
        self,
        *args: Union[str, List[str]],
        id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_integration_builder_status(
        self,
        *args: Union[str, List[str]],
        id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def upload_integration_builder(
        self,
        *,
        id: Optional[str] = None,
        source_id: Optional[str] = None,
        data: Optional[str] = None,
        body: Optional[dict] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_asset_inventory(
        self,
        *,
        integration_id: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        resource_type: Optional[str] = None,
        access_level: Optional[str] = None,
        last_accessed: Optional[str] = None,
        last_modified: Optional[str] = None,
        resource_name: Optional[str] = None,
        password_protected: Optional[bool] = None,
        resource_owner: Optional[str] = None,
        resource_owner_enabled: Optional[bool] = None,
        unmanaged_domain: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_device_inventory(
        self,
        *,
        integration_id: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        email: Optional[str] = None,
        privileged_only: Optional[bool] = None,
        unassociated_devices: Optional[bool] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_integrations(
        self,
        *,
        saas_id: Optional[str] = None,
        integration_id: Optional[str] = None,
        saas_name: Optional[str] = None,
        alias: Optional[str] = None,
        business_owners: Optional[str] = None,
        org_domain: Optional[str] = None,
        status: Optional[str] = None,
        enabled: Optional[bool] = None,
        is_beta: Optional[bool] = None,
        last_run: Optional[str] = None,
        integration_progress: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_activity_monitor(
        self,
        *,
        integration_id: Optional[str] = None,
        actor: Optional[str] = None,
        category: Optional[str] = None,
        projection: Optional[str] = None,
        from_date: Optional[str] = None,
        to_date: Optional[str] = None,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_supported_saas(
        self,
        *,
        id: Optional[str] = None,
        include_schema: Optional[bool] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_system_logs(
        self,
        *,
        from_date: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        to_date: Optional[str] = None,
        total_count: Optional[bool] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_system_users(
        self,
        *,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_user_inventory(
        self,
        *,
        integration_id: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        email: Optional[str] = None,
        privileged_only: Optional[bool] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def connect_check_tag(
        self,
        *,
        id: Optional[str] = None,
        tag_id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def create_app_journal_comment(
        self,
        *,
        id: Optional[Union[str, List[str]]] = None,
        note: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def create_check_journal_comment(
        self,
        *,
        id: Optional[Union[str, List[str]]] = None,
        note: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def create_user_journal_comment(
        self,
        *,
        id: Optional[Union[str, List[str]]] = None,
        note: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def disconnect_check_tag(
        self,
        *,
        id: Optional[str] = None,
        tag_id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_ai_agent_details(
        self,
        *args: Union[str, List[str]],
        id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_ai_agents_inventory(
        self,
        *,
        name: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        integration_id: Optional[str] = None,
        access: Optional[str] = None,
        agent_owner: Optional[str] = None,
        tool_type: Optional[str] = None,
        knowledge_source: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_app_journal(
        self,
        *,
        id: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        author: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_check_journal(
        self,
        *,
        id: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        author: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_check_params(
        self,
        *args: Union[str, List[str]],
        id: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_check_tags(
        self,
        *,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_user_journal(
        self,
        *,
        id: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        author: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def restore_affected_entity(
        self,
        *,
        id: Optional[str] = None,
        entities: Optional[str] = None,
        body: Optional[dict] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def restore_security_check(
        self,
        *,
        id: Optional[str] = None,
        body: Optional[dict] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def set_check_param(
        self,
        *,
        id: Optional[str] = None,
        all_future_instances: Optional[bool] = None,
        param_name: Optional[str] = None,
        reason: Optional[str] = None,
        value: Optional[str] = None,
        body: Optional[dict] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_security_check_change_log(
        self,
        *,
        action: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        app: Optional[str] = None,
        check_id: Optional[str] = None,
        from_date: Optional[str] = None,
        to_date: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def set_check_impact(
        self,
        *,
        id: Optional[str] = None,
        all_future_instances: Optional[bool] = None,
        impact: Optional[str] = None,
        reason: Optional[str] = None,
        body: Optional[dict] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def create_discovered_vendor_journal_comment_v3(
        self,
        *,
        id: Optional[Union[str, List[str]]] = None,
        note: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_discovered_instances(
        self,
        *,
        primary_domain: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        name: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_discovered_vendor_devices(
        self,
        *,
        primary_domain: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        domain: Optional[str] = None,
        instances: Optional[str] = None,
        department: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_discovered_vendor_journal_v3(
        self,
        *,
        id: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        author: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_discovered_vendors(
        self,
        *,
        primary_domain: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        vendor_name: Optional[str] = None,
        relevance: Optional[str] = None,
        category: Optional[str] = None,
        include_departments: Optional[bool] = None,
        department: Optional[str] = None,
        login_indicator: Optional[bool] = None,
        has_oauth_apps: Optional[bool] = None,
        has_signin_apps: Optional[bool] = None,
        last_seen: Optional[str] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def get_vendor_details(
        self,
        *,
        primary_domain: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        parameters: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def save_integration_v3(
        self,
        *,
        alias: Optional[str] = None,
        api_token: Optional[str] = None,
        business_owners: Optional[list] = None,
        enabled: Optional[bool] = None,
        extra_fields: Optional[dict] = None,
        id: Optional[str] = None,
        org_domains: Optional[Union[str, List[str]]] = None,
        password: Optional[str] = None,
        saas_id: Optional[str] = None,
        username: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    def update_discovered_vendor_relevance(
        self,
        *,
        primary_domain: Optional[str] = None,
        reason: Optional[str] = None,
        relevance: Optional[str] = None,
        body: Optional[dict] = None,
    ) -> Union[Dict[str, Union[int, dict]], Result]: ...

    ConnectCheckTagV3 = connect_check_tag
    CreateAppJournalCommentV3 = create_app_journal_comment
    CreateCheckJournalCommentV3 = create_check_journal_comment
    CreateDiscoveredVendorJournalCommentV3 = create_discovered_vendor_journal_comment_v3
    CreateUserJournalCommentV3 = create_user_journal_comment
    DisconnectCheckTagV3 = disconnect_check_tag
    GetAiAgentDetails = get_ai_agent_details
    GetAiAgentsInventory = get_ai_agents_inventory
    GetAppJournalV3 = get_app_journal
    GetCheckJournalV3 = get_check_journal
    GetCheckParamsV3 = get_check_params
    GetCheckTagsV3 = get_check_tags
    GetDiscoveredInstances = get_discovered_instances
    GetDiscoveredVendorDevices = get_discovered_vendor_devices
    GetDiscoveredVendorJournalV3 = get_discovered_vendor_journal_v3
    GetDiscoveredVendors = get_discovered_vendors
    GetMetricsV3 = get_metrics
    GetAlertsV3 = get_alerts
    GetAppInventoryUsers = get_application_users
    GetAppInventory = get_application_inventory
    GetSecurityCheckAffectedV3 = get_security_check
    DismissAffectedEntityV3 = dismiss_affected_entity
    DismissSecurityCheckV3 = dismiss_security_check
    GetSecurityCheckChangeLogV3 = get_security_check_change_log
    GetSecurityChecksV3 = get_security_checks
    GetSecurityCheckComplianceV3 = get_security_check_compliance
    GetUserJournalV3 = get_user_journal
    GetVendorDetails = get_vendor_details
    IntegrationBuilderEndTransactionV3 = complete_integration_upload
    IntegrationBuilderResetV3 = reset_integration_builder
    IntegrationBuilderGetStatusV3 = get_integration_builder_status
    IntegrationBuilderUploadV3 = upload_integration_builder
    GetAssetInventoryV3 = get_asset_inventory
    GetDeviceInventoryV3 = get_device_inventory
    GetIntegrationsV3 = get_integrations
    GetActivityMonitorV3 = get_activity_monitor
    GetSupportedSaasV3 = get_supported_saas
    GetSystemLogsV3 = get_system_logs
    GetSystemUsersV3 = get_system_users
    GetUserInventoryV3 = get_user_inventory
    RestoreAffectedEntityV3 = restore_affected_entity
    RestoreSecurityCheckV3 = restore_security_check
    SaveIntegrationV3 = save_integration_v3
    SetCheckImpactV3 = set_check_impact
    SetCheckParamV3 = set_check_param
    UpdateDiscoveredVendorRelevance = update_discovered_vendor_relevance
