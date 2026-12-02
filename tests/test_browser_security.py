# test_browser_security.py
# This class tests the browser_security service class

import os
import sys

from tests import test_authorization as Authorization

sys.path.append(os.path.abspath('src'))
from falconpy import BrowserSecurity

auth = Authorization.TestAuthorization()
config = auth.getConfigObject()
falcon = BrowserSecurity(auth_object=config)
AllowedResponses = [200, 201, 207, 400, 403, 404, 429]


class TestBrowserSecurity:
    def test_all_code_paths(self):
        error_checks = True
        tests = {
            "CombinedQueryAgents": falcon.query_combined_seraphic_agents(limit="string", search="string", skip="string",
                                                                         sort="string", application="string",
                                                                         application_name="string",
                                                                         application_version="string", browser_name="string",
                                                                         browser_version="string", deployment_method="string",
                                                                         email="string", first_seen="string",
                                                                         host_id="string", hostname="string", id="string",
                                                                         last_seen="string", os_name="string",
                                                                         platform="string", policy_updated="string",
                                                                         protection_type="string", status="string",
                                                                         username="string"),
            "ClassifyDomains": falcon.classify_domains(domains="string"),
            "ActivateAgents": falcon.activate_agents(ids="string"),
            "DeactivateAgents": falcon.deactivate_agents(ids="string"),
            "ApplyAgentTasks": falcon.apply_agent_tasks(agent_id="string", actions="string", ttl="string"),
            "GetAgents": falcon.get_seraphic_agents(ids="12345678"),
            "GetAuditLogsMixin0": falcon.get_seraphic_audit_logs(ids="12345678"),
            "GetDestinationGroups": falcon.get_destination_groups(ids="12345678"),
            "CreateDestinationGroup": falcon.create_destination_group(classification="string", countries="string",
                                                                      description="string", domains="string",
                                                                      ipsRange="string", match_ips="string", name="string",
                                                                      singleIps="string", top_level_domains="string"),
            "DeleteDestinationGroup": falcon.delete_destination_group(id="12345678"),
            "UpdateDestinationGroup": falcon.update_destination_group(id="string", classification="string",
                                                                      countries="string", description="string",
                                                                      domains="string", ipsRange="string", match_ips="string",
                                                                      name="string", singleIps="string",
                                                                      top_level_domains="string"),
            "GetExtensionAnalysis": falcon.get_extension_analysis(store="string", id="string"),
            "GetRules": falcon.get_seraphic_rules(ids="12345678"),
            "UpdateRuleMixin0": falcon.update_seraphic_rule(id="string", addExtensionIds="string", addExtensionNames="string",
                                                            destinations="string", removeExtensionIds="string",
                                                            removeExtensionNames="string", status="string", targets="string"),
            "GetTenantSettings": falcon.get_tenant_settings(),
            "GetUrlDomainLists": falcon.get_url_domain_lists(ids=["string"], skip=1, limit=1),
            "AddUrlDomainList": falcon.add_url_domain_list(integrationId="string", urls="string"),
            "DeleteUrlDomainList": falcon.delete_url_domain_list(id="12345678"),
            "QueryAgents": falcon.query_seraphic_agents(limit="string", search="string", skip="string", sort="string",
                                                        application="string", application_name="string",
                                                        application_version="string", browser_name="string",
                                                        browser_version="string", deployment_method="string", email="string",
                                                        first_seen="string", host_id="string", hostname="string", id="string",
                                                        last_seen="string", os_name="string", platform="string",
                                                        policy_updated="string", protection_type="string", status="string",
                                                        username="string"),
            "QueryDestinationGroups": falcon.query_destination_groups(exclude="string", filter="string", limit="string",
                                                                      search="string", skip="string", sort="string"),
            "QueryRulesMixin0": falcon.query_seraphic_rules(category="string", advanced_filter="string", exclude="string",
                                                            filter="string", limit="string", rule_ids="string",
                                                            search="string", skip="string", sort="string"),
            "CreateSensitiveDataProfile": falcon.create_sensitive_data_profile(apply_exact_match="string",
                custom_regex="string", description="string",
                name="string", predefined_piis="string"),
            "DeleteSensitiveDataProfile": falcon.delete_sensitive_data_profile(id="12345678"),
            "GetSensitiveDataProfiles": falcon.get_sensitive_data_profiles(ids="12345678"),
            "QuerySensitiveDataProfiles": falcon.query_sensitive_data_profiles(advanced_filter="string", exclude="string",
                filter="string", limit="string",
                search="string", skip="string", sort="string"),
            "UpdateSensitiveDataProfile": falcon.update_sensitive_data_profile(id="string", apply_exact_match="string",
                custom_regex="string", description="string",
                name="string", predefined_piis="string"),
            "CombinedQueryAuditLogEntries": falcon.combined_query_audit_log_entries(end="string", limit="string",
                search="string", skip="string",
                sort="string", start="string",
                created_by="string", created_ip="string",
                log_type="string"),
            "CombinedQueryBrowserExtensions": falcon.combined_query_browser_extensions(limit="string", search="string",
                skip="string", sort="string",
                classification_privacy_policy_score="string",
                classification_rating="string",
                classification_reviews_count="string",
                classification_risk_score="string",
                classification_users_count="string",
                classified="string", name="string",
                risk_severity="string",
                total_installations="string",
                type="string", webstore_name="string"),
            "DeleteSensitiveDataProfiles": falcon.delete_sensitive_data_profiles(ids="12345678"),
            "GetAuditLogEntries": falcon.get_audit_log_entries(ids="12345678"),
            "GetBrowserExtensions": falcon.get_browser_extensions(ids="12345678"),
            "QueryAuditLogEntries": falcon.query_audit_log_entries(end="string", limit="string", search="string",
                skip="string", sort="string", start="string",
                created_by="string", created_ip="string",
                log_type="string"),
            "QueryBrowserExtensions": falcon.query_browser_extensions(limit="string", search="string", skip="string",
                sort="string",
                classification_privacy_policy_score="string",
                classification_rating="string",
                classification_reviews_count="string",
                classification_risk_score="string",
                classification_users_count="string",
                classified="string", name="string",
                risk_severity="string", total_installations="string",
                type="string", webstore_name="string"),
            "QueryRulesByCategory": falcon.query_rules_by_category(category="string", advanced_filter="string",
                exclude="string", filter="string", limit="string",
                rule_ids="string", search="string", skip="string",
                sort="string"),
            "UpdateBrowserRule": falcon.update_browser_rule(id="string", addExtensionIds="string", addExtensionNames="string",
                destinations="string", removeExtensionIds="string",
                removeExtensionNames="string", status="string", targets="string"),
        }
        for key in tests:
            if tests[key]["status_code"] not in AllowedResponses:
                error_checks = False
        assert error_checks

    def test_payload_coverage(self):
        """Exercise nested payload builder branches."""
        falcon.query_combined_seraphic_agents(application="string", application_name="string", application_version="string", browser_name="string", browser_version="string", deployment_method="string", email="string", first_seen="string", host_id="string", hostname="string", id="string", last_seen="string", os_name="string", platform="string", policy_updated="string", protection_type="string", status="string", username="string")
        falcon.query_seraphic_agents(application="string", application_name="string", application_version="string", browser_name="string", browser_version="string", deployment_method="string", email="string", first_seen="string", host_id="string", hostname="string", id="string", last_seen="string", os_name="string", platform="string", policy_updated="string", protection_type="string", status="string", username="string")
        falcon.combined_query_audit_log_entries(created_by="string", created_ip="string", log_type="string")
        falcon.combined_query_browser_extensions(classification_privacy_policy_score="string", classification_rating="string", classification_reviews_count="string", classification_risk_score="string", classification_users_count="string", classified="string", name="string", risk_severity="string", total_installations="string", type="string", webstore_name="string")
        falcon.query_audit_log_entries(created_by="string", created_ip="string", log_type="string")
        falcon.query_browser_extensions(classification_privacy_policy_score="string", classification_rating="string", classification_reviews_count="string", classification_risk_score="string", classification_users_count="string", classified="string", name="string", risk_severity="string", total_installations="string", type="string", webstore_name="string")
        assert True
