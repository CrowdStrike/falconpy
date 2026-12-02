# test_forensics.py
# This class tests the forensics service class

import os
import sys

from tests import test_authorization as Authorization

sys.path.append(os.path.abspath('src'))
from falconpy import Forensics

auth = Authorization.TestAuthorization()
config = auth.getConfigObject()
falcon = Forensics(auth_object=config)
AllowedResponses = [200, 201, 207, 400, 403, 404, 429]


class TestForensics:
    def test_all_code_paths(self):
        error_checks = True
        tests = {
            "GetCollectionCountsByV1": falcon.get_hec_collection_counts(filter="string", limit="string", offset="string",
                                                                        sort="string"),
            "GetCombinedCollectionsV1": falcon.get_combined_hec_collections(ids=["string"], filter="string", limit="string",
                                                                            offset="string", sort="string"),
            "GetCombinedCollectorsV1": falcon.get_combined_hec_collectors(ids=["string"], filter="string", limit="string",
                                                                          offset="string", sort="string"),
            "GetCombinedConfigsV1": falcon.get_combined_hec_configs(ids=["string"], filter="string", limit="string",
                                                                    offset="string", sort="string"),
            "GetCombinedTemplatesV1": falcon.get_combined_hec_templates(ids=["string"], filter="string", limit="string",
                                                                        offset="string", sort="string"),
            "ValidateCollectionV1": falcon.validate_hec_collection(platform="string", collector="string", name="string",
                                                                   options="string"),
            "GetCollectionsV1": falcon.get_hec_collections(ids=["string"], platform="string", aids=["string"],
                                                           ffcids=["string"], states=["string"], sort="string"),
            "PutCollectionsV1": falcon.update_hec_collections(aids="string", collection_tag="string", config_id="string",
                                                              deadline="string", ffcids="string", id="string",
                                                              platform="string", priority="string", self_destruct="string"),
            "PostCollectionsV1": falcon.create_hec_collections(aids="string", collection_tag="string", config_id="string",
                                                               deadline="string", ffcids="string", id="string",
                                                               platform="string", priority="string", self_destruct="string"),
            "DeleteCollectionsV1": falcon.delete_hec_collections(ids="12345678"),
            "PostDeployV1": falcon.deploy_hec_collector(aids="string", no_proxy="string", proxy_host="string",
                                                        proxy_port="string", queue_offline="string"),
            "PostCollectorsV1": falcon.shutdown_hec_collectors(aids="string", ffcids="string", force="string",
                                                               platform="string", self_destruct="string"),
            "GetCollectorsV1": falcon.get_hec_collectors(ids=["string"], platform="string", sort="string"),
            "GetConfigDownloadV1": falcon.download_hec_config(id="string", collection_tag="string", self_destruct=True),
            "ValidateConfigV1": falcon.validate_hec_config(collections="string", description="string", id="string",
                                                           is_default="string", name="string", platform="string",
                                                           tag="string"),
            "GetConfigsV1": falcon.get_hec_configs(ids="12345678"),
            "PutConfigsV1": falcon.upsert_hec_config(collections="string", description="string", id="string",
                                                     is_default="string", name="string", platform="string", tag="string"),
            "PostConfigsV1": falcon.create_hec_config(collections="string", description="string", id="string",
                                                      is_default="string", name="string", platform="string", tag="string"),
            "DeleteConfigsV1": falcon.delete_hec_config(ids="12345678"),
            "GetTemplatesV1": falcon.get_hec_templates(ids="12345678"),
            "SearchCollectionsV1": falcon.search_hec_collections(platform="string", states=["string"], aids=["string"],
                                                                 ffcids=["string"], filter="string", limit="string",
                                                                 offset="string", sort="string"),
            "SearchCollectorsV1": falcon.search_hec_collectors(platform="string", filter="string", limit="string",
                                                               offset="string", sort="string"),
            "SearchConfigsV1": falcon.search_hec_configs(filter="string", limit="string", offset="string", sort="string"),
            "SearchTemplatesV1": falcon.search_hec_templates(filter="string", limit="string", offset="string", sort="string"),
        }
        for key in tests:
            if tests[key]["status_code"] not in AllowedResponses:
                error_checks = False
        assert error_checks

    def test_payload_coverage(self):
        """Exercise nested payload builder branches."""
        falcon.validate_hec_collection(collector="string", name="string", options="string")
        assert True
