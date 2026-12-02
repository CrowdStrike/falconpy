# test_saas_security.py
# This class tests the SaasSecurity service class

# import json
import os
import sys
import pytest

# Authentication via the test_authorization.py
from tests import test_authorization as Authorization

# Classes to test - manually imported from sibling folder
from falconpy import SaasSecurity
# Import our sibling src folder into the path
sys.path.append(os.path.abspath('src'))

auth = Authorization.TestAuthorization()
config = auth.getConfigObject()
falcon = SaasSecurity(auth_object=config)
AllowedResponses = [200, 201, 207, 400, 403, 404, 429, 500]


class TestSaasSecurity:
    @pytest.mark.skipif(config.base_url == "https://api.laggar.gcw.crowdstrike.com",
                        reason="Unit testing unavailable on US-GOV-1"
                        )
    def test_all_code_paths(self):
        error_checks = True
        tests = {
            "GetMetricsV3": falcon.GetMetricsV3(),
            "GetAlertsV3": falcon.GetAlertsV3(),
            "GetAppInventoryUsers": falcon.GetAppInventoryUsers(item_id="1234567|||app123"),
            "GetAppInventory": falcon.GetAppInventory(),
            "GetSecurityCheckAffectedV3": falcon.GetSecurityCheckAffectedV3(id="1234567"),
            "DismissAffectedEntityV3": falcon.DismissAffectedEntityV3(id="1234567", entities="whatever", reason="whatever"),
            "DismissSecurityCheckV3": falcon.DismissSecurityCheckV3(id="1234567", reason="whatever"),
            "GetSecurityChecksV3": falcon.GetSecurityChecksV3(),
            "GetSecurityCheckComplianceV3": falcon.GetSecurityCheckComplianceV3(id="1234567"),
            "IntegrationBuilderEndTransactionV3": falcon.IntegrationBuilderEndTransactionV3(id="1234567"),
            "IntegrationBuilderResetV3": falcon.IntegrationBuilderResetV3(id="1234567"),
            "IntegrationBuilderGetStatusV3": falcon.IntegrationBuilderGetStatusV3(id="1234567"),
            "IntegrationBuilderUploadV3": falcon.IntegrationBuilderUploadV3(id="1234567", source_id="source123", data="whatever"),
            "GetAssetInventoryV3": falcon.GetAssetInventoryV3(),
            "GetDeviceInventoryV3": falcon.GetDeviceInventoryV3(),
            "GetIntegrationsV3": falcon.GetIntegrationsV3(),
            "GetActivityMonitorV3": falcon.GetActivityMonitorV3(integration_id="1234567"),
            "GetSupportedSaasV3": falcon.GetSupportedSaasV3(),
            "GetSystemLogsV3": falcon.GetSystemLogsV3(),
            "GetSystemUsersV3": falcon.GetSystemUsersV3(),
            "GetUserInventoryV3": falcon.GetUserInventoryV3(),
            "ConnectCheckTagV3": falcon.connect_check_tag(id="string", tag_id="string"),
            "CreateAppJournalCommentV3": falcon.create_app_journal_comment(id="string", note="string"),
            "CreateCheckJournalCommentV3": falcon.create_check_journal_comment(id="string", note="string"),
            "CreateUserJournalCommentV3": falcon.create_user_journal_comment(id="string", note="string"),
            "DisconnectCheckTagV3": falcon.disconnect_check_tag(id="string", tag_id="string"),
            "GetAiAgentDetails": falcon.get_ai_agent_details(id="12345678"),
            "GetAiAgentsInventory": falcon.get_ai_agents_inventory(name="string", limit=1, offset=1, integration_id="string",
                access="string", agent_owner="string", tool_type="string",
                knowledge_source="string"),
            "GetAppJournalV3": falcon.get_app_journal(id="string", limit=1, offset=1, author="string"),
            "GetCheckJournalV3": falcon.get_check_journal(id="string", limit=1, offset=1, author="string"),
            "GetCheckParamsV3": falcon.get_check_params(id="12345678"),
            "GetCheckTagsV3": falcon.get_check_tags(),
            "GetUserJournalV3": falcon.get_user_journal(id="string", limit=1, offset=1, author="string"),
            "RestoreAffectedEntityV3": falcon.restore_affected_entity(id="string", entities="string"),
            "RestoreSecurityCheckV3": falcon.restore_security_check(id="string"),
            "SetCheckParamV3": falcon.set_check_param(id="string", all_future_instances="string", param_name="string",
                reason="string", value="string"),
            "GetSecurityCheckChangeLogV3": falcon.get_security_check_change_log(action="string", limit=1, offset=1,
                app="string", check_id="string",
                from_date="string", to_date="string",
                total_count=True),
            "SetCheckImpactV3": falcon.set_check_impact(id="string", all_future_instances="string", impact="string",
                reason="string"),
            "CreateDiscoveredVendorJournalCommentV3": falcon.create_discovered_vendor_journal_comment_v3(id="string",
                note="string"),
            "GetDiscoveredInstances": falcon.get_discovered_instances(primary_domain="string", limit=1, offset=1,
                name="string"),
            "GetDiscoveredVendorDevices": falcon.get_discovered_vendor_devices(primary_domain="string", limit=1, offset=1,
                domain="string", instances="string",
                department="string"),
            "GetDiscoveredVendorJournalV3": falcon.get_discovered_vendor_journal_v3(id="string", limit=1, offset=1,
                author="string"),
            "GetDiscoveredVendors": falcon.get_discovered_vendors(primary_domain="string", limit=1, offset=1,
                vendor_name="string", relevance="string", category="string",
                include_departments=True, department="string",
                login_indicator=True, has_oauth_apps=True,
                has_signin_apps=True, last_seen="string"),
            "GetVendorDetails": falcon.get_vendor_details(primary_domain="string", limit=1, offset=1),
            "SaveIntegrationV3": falcon.save_integration_v3(alias="string", api_token="string", business_owners="string",
                enabled="string", extra_fields="string", id="string",
                org_domains="string", password="string", saas_id="string",
                username="string"),
            "UpdateDiscoveredVendorRelevance": falcon.update_discovered_vendor_relevance(primary_domain="string",
                reason="string", relevance="string"),
        }
        for key in tests:
            if tests[key]["status_code"] not in AllowedResponses:
                error_checks = False
                # print(key)
                # print(tests[key])
        assert error_checks
