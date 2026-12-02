# test_cloud_google_cloud_registration.py
# This class tests the cloud_google_cloud_registration service class

# import json
import os
import sys

# Authentication via the test_authorization.py
from tests import test_authorization as Authorization

# Import our sibling src folder into the path
sys.path.append(os.path.abspath('src'))
# Classes to test - manually imported from sibling folder
from falconpy import CloudGoogleCloudRegistration

auth = Authorization.TestAuthorization()
config = auth.getConfigObject()
falcon = CloudGoogleCloudRegistration(auth_object=config)
AllowedResponses = [200, 201, 207, 400, 403, 404, 429, 500]


class TestCloudGoogleCloudRegistration:
    def test_all_code_paths(self):
        error_checks = True
        tests = {
            "cloud_registration_gcp_trigger_health_check": falcon.trigger_health_check(ids="12345678"),
            "cloud_registration_gcp_get_registration": falcon.get_registration(ids="12345678"),
            "cloud_registration_gcp_put_registration": falcon.update_registration(deployment_method="1234567",
                                                                                  entity_id=["1234567"],
                                                                                  excluded_project_patterns=["whatever"],
                                                                                  falcon_client_key_id="1234567",
                                                                                  falcon_client_key_type="whatever",
                                                                                  infra_manager_region="us-central1",
                                                                                  infra_project_id="project-123",
                                                                                  labels={"key": "value"},
                                                                                  products=[{"product": "cspm", "features": ["feature1"]}],
                                                                                  registration_name="test-registration",
                                                                                  registration_scope="organization",
                                                                                  resource_name_prefix="prefix",
                                                                                  resource_name_suffix="suffix",
                                                                                  tags={"tag1": "value1"},
                                                                                  wif_project_id="wif-project-123"),
            "cloud_registration_gcp_create_registration": falcon.create_registration(deployment_method="1234567",
                                                                                     entity_id=["1234567"],
                                                                                     excluded_project_patterns=["whatever"],
                                                                                     falcon_client_key_id="1234567",
                                                                                     falcon_client_key_type="whatever",
                                                                                     infra_manager_region="us-central1",
                                                                                     infra_project_id="project-123",
                                                                                     labels={"key": "value"},
                                                                                     products=[{"product": "cspm", "features": ["feature1"]}],
                                                                                     registration_name="test-registration",
                                                                                     registration_scope="organization",
                                                                                     resource_name_prefix="prefix",
                                                                                     resource_name_suffix="suffix",
                                                                                     tags={"tag1": "value1"},
                                                                                     wif_project_id="wif-project-123"),
            "cloud_registration_gcp_update_registration": falcon.cloud_registration_gcp_update_registration(ids="12345678",
                                                                                                            deployment_method="1234567",
                                                                                                            entity_id=["1234567"],
                                                                                                            excluded_project_patterns=["whatever"],
                                                                                                            falcon_client_key_id="1234567",
                                                                                                            falcon_client_key_type="whatever",
                                                                                                            infra_manager_region="us-central1",
                                                                                                            infra_project_id="project-123",
                                                                                                            labels={"key": "value"},
                                                                                                            products=[{"product": "cspm", "features": ["feature1"]}],
                                                                                                            registration_name="test-registration",
                                                                                                            registration_scope="organization",
                                                                                                            resource_name_prefix="prefix",
                                                                                                            resource_name_suffix="suffix",
                                                                                                            tags={"tag1": "value1"},
                                                                                                            wif_project_id="wif-project-123"),
            "cloud_registration_gcp_delete_registration": falcon.delete_registration(ids="12345678"),
            "cloud_registration_gcp_get_entities": falcon.get_entities(ids=["string"]),
            "cloud_registration_gcp_post_terraform_script": falcon.cloud_registration_gcp_post_terraform_script(resources="string"),
            "cloud_registration_gcp_post_infra_manager_script": falcon.generate_gcp_infra_manager_script(resources="string"),
            "cloud_registration_gcp_check_workspace_availability": falcon.check_workspace_availability(customer_id="string",
                organization_id="string",
                exclude_gcp_registration_id="string"),
            "cloud_registration_gcp_delete_workspace_registration": falcon.delete_workspace_registration(gcp_registration_id="string"),
            "cloud_registration_gcp_get_user_scripts_download": falcon.get_user_scripts_download(parent_type="string",
                ids=["string"]),
            "cloud_registration_gcp_post_workspace_infra_manager_script": falcon.post_workspace_infra_manager_script(resources="string"),
            "cloud_registration_gcp_post_workspace_terraform_script": falcon.post_workspace_terraform_script(resources="string"),
        }
        for key in tests:
            if tests[key]["status_code"] not in AllowedResponses:
                if not (key == "cloud_registration_gcp_trigger_health_check" and tests[key]["status_code"] == 500):
                    error_checks = False
                # print(key)
                # print(tests[key])
        assert error_checks
