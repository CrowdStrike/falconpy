# test_cloud_azure_registration.py
# This class tests the cloud_azure_registration service class

# import json
import os
import sys

# Authentication via the test_authorization.py
from tests import test_authorization as Authorization

# Import our sibling src folder into the path
sys.path.append(os.path.abspath('src'))
# Classes to test - manually imported from sibling folder
from falconpy import CloudAzureRegistration

auth = Authorization.TestAuthorization()
config = auth.getConfigObject()
falcon = CloudAzureRegistration(auth_object=config)
AllowedResponses = [200, 201, 207, 400, 403, 404, 429]

AZURE_PAYLOAD = {
  "resource": {
    "account_type": "string",
    "additional_features": [
      {
        "feature": "string",
        "product": "string",
        "subscription_ids": [
          "string"
        ]
      }
    ],
    "additional_properties": {},
    "api_client_key_id": "string",
    "api_client_key_type": "string",
    "cs_infra_region": "string",
    "cs_infra_subscription_id": "string",
    "deployment_method": "string",
    "deployment_stack_host_id": "string",
    "deployment_stack_name": "string",
    "dspm_regions": "string,string",
    "environment": "string",
    "event_hub_settings": [
      {
        "cid": "string",
        "consumer_group": "string",
        "event_hub_id": "string",
        "purpose": "string",
        "tenant_id": "string"
      }
    ],
    "management_group_ids": [
      "string"
    ],
    "microsoft_graph_permission_ids": [
      "string"
    ],
    "microsoft_graph_permission_ids_readonly": True,
    "products": [
      {
        "features": [
          "string"
        ],
        "product": "string"
      }
    ],
    "resource_name_prefix": "string",
    "resource_name_suffix": "string",
    "status": "string",
    "subscription_ids": [
      "string"
    ],
    "tags": {
      "additionalProp1": "string",
      "additionalProp2": "string",
      "additionalProp3": "string"
    },
    "template_version": "string",
    "tenant_id": "string"
  }
}

class TestCloudAzureRegistration:
    def test_all_code_paths(self):
        error_checks = True
        tests = {
            "cloud_registration_azure_delete_legacy_subscription": falcon.delete_legacy_subscription(subscription_id="12345678"),
            "cloud_registration_azure_trigger_health_check": falcon.health_check(tenant_id="12345678"),
            "cloud_registration_azure_get_registration": falcon.get_registration(tenant_id="12345678"),
            "cloud_registration_azure_create_registration": falcon.create_registration(**AZURE_PAYLOAD["resource"]),
            "cloud_registration_azure_update_registration": falcon.update_registration(**AZURE_PAYLOAD["resource"]),
            "cloud_registration_azure_delete_registration": falcon.delete_registration(tenant_ids="12345678"),
            "download_azure_script": falcon.deployment_script(tenant_id="12345678"),
            "cloud_registration_azure_download_script": falcon.download_script(tenant_id="12345678"),
            "cloud_registration_azure_validate_registration": falcon.validate_registration(tenant_id="12345678", stack_name="12345678"),
            "cloud_registration_azure_create_suppressions": falcon.cloud_registration_azure_create_suppressions(resources="string"),
            "cloud_registration_azure_delete_suppressions": falcon.cloud_registration_azure_delete_suppressions(),
            "cloud_registration_azure_get_issue_suppression_values_by_field": falcon.cloud_registration_azure_get_issue_suppression_values_by_field(registration_id="string",
                field="string"),
            "cloud_registration_azure_get_issue_values_by_field": falcon.cloud_registration_azure_get_issue_values_by_field(registration_id="string",
                filter="string",
                field="string"),
            "cloud_registration_azure_get_issues": falcon.cloud_registration_azure_get_issues(registration_id="string",
                filter="string", sort="string",
                group_by="string", limit=1,
                offset=1),
            "cloud_registration_azure_get_script": falcon.cloud_registration_azure_get_script(tenant_id="string"),
            "cloud_registration_azure_get_script_versions": falcon.cloud_registration_azure_get_script_versions(deployment_method="string",
                sort="string",
                limit=1,
                offset=1),
            "cloud_registration_azure_get_suppressions": falcon.cloud_registration_azure_get_suppressions(registration_id="string",
                filter="string",
                sort="string",
                limit=1, offset=1),
            "cloud_registration_azure_update_suppressions": falcon.cloud_registration_azure_update_suppressions(resources="string"),
            "cloud_registration_azure_download_certificate": falcon.download_certificate(tenant_id=["string"]),
            "cloud_registration_azure_refresh_certificate": falcon.refresh_certificate(client_id="string",
                days_valid="string",
                permission_set_id="string",
                tenant_id="string"),
        }
        for key in tests:
            if tests[key]["status_code"] not in AllowedResponses:
                error_checks = False
                # print(key)
                # print(tests[key])
        assert error_checks

    def test_payload_coverage(self):
        """Exercise nested payload builder branches."""
        falcon.cloud_registration_azure_create_registration(account_type="string", additional_features="string", additional_properties="string", api_client_key_id="string", api_client_key_type="string", cs_infra_region="string", cs_infra_subscription_id="string", cs_infra_subscription_name="string", deployment_method="string", deployment_stack_host_id="string", deployment_stack_host_region="string", deployment_stack_name="string", dspm_custom_vnet_configuration="string", dspm_host_subscription_id="string", dspm_network_configuration_type="string", dspm_regions="string", environment="string", event_hub_settings="string", management_group_ids="string", microsoft_graph_permission_ids="string", microsoft_graph_permission_ids_readonly="string", primary_domain="string", products="string", registration_description="string", registration_name="string", resource_name_prefix="string", resource_name_suffix="string", status="string", subscription_ids="string", tags="string", template_version="string", tenant_id="string", tenant_name="string", vulnerability_scanning_custom_vnet_configuration="string", vulnerability_scanning_host_subscription_id="string", vulnerability_scanning_network_configuration_type="string", vulnerability_scanning_regions="string")
        falcon.cloud_registration_azure_update_registration(account_type="string", additional_features="string", additional_properties="string", api_client_key_id="string", api_client_key_type="string", cs_infra_region="string", cs_infra_subscription_id="string", cs_infra_subscription_name="string", deployment_method="string", deployment_stack_host_id="string", deployment_stack_host_region="string", deployment_stack_name="string", dspm_custom_vnet_configuration="string", dspm_host_subscription_id="string", dspm_network_configuration_type="string", dspm_regions="string", environment="string", event_hub_settings="string", management_group_ids="string", microsoft_graph_permission_ids="string", microsoft_graph_permission_ids_readonly="string", primary_domain="string", products="string", registration_description="string", registration_id="string", registration_name="string", resource_name_prefix="string", resource_name_suffix="string", status="string", subscription_ids="string", tags="string", template_version="string", tenant_id="string", tenant_name="string", vulnerability_scanning_custom_vnet_configuration="string", vulnerability_scanning_host_subscription_id="string", vulnerability_scanning_network_configuration_type="string", vulnerability_scanning_regions="string")
        assert True


class TestCloudAzureRegistrationLegacyBooleans:
    """Confirm a False retain_client is sent when deleting legacy subscriptions."""

    @staticmethod
    def _capture(monkeypatch):
        """Intercept process_service_request, recording the body it receives."""
        import falconpy.cloud_azure_registration as azure_mod

        captured = {}

        def fake_request(**kwargs):
            captured.update(kwargs)
            return {"status_code": 200, "body": {}, "headers": {}}

        monkeypatch.setattr(azure_mod, "process_service_request", fake_request)
        return captured

    def test_false_is_sent(self, monkeypatch):
        """retain_client=False must reach the API instead of being dropped."""
        captured = self._capture(monkeypatch)
        falcon.delete_legacy_subscription(subscription_id="sub", tenant_id="ten", retain_client=False)
        assert captured["body"] == {"resources": [{"retain_client": False, "subscription_id": "sub", "tenant_id": "ten"}]}

    def test_true_is_sent(self, monkeypatch):
        """retain_client=True is still sent."""
        captured = self._capture(monkeypatch)
        falcon.delete_legacy_subscription(subscription_id="sub", tenant_id="ten", retain_client=True)
        assert captured["body"] == {"resources": [{"retain_client": True, "subscription_id": "sub", "tenant_id": "ten"}]}

    def test_omitted_stays_omitted(self, monkeypatch):
        """retain_client is not added when it is not passed, and empty strings are still dropped."""
        captured = self._capture(monkeypatch)
        falcon.delete_legacy_subscription(subscription_id="sub", tenant_id="")
        assert captured["body"] == {"resources": [{"subscription_id": "sub"}]}
