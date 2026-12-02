# test_federated_connections.py
# This class tests the federated_connections service class

import os
import sys

from tests import test_authorization as Authorization

sys.path.append(os.path.abspath('src'))
from falconpy import FederatedConnections

auth = Authorization.TestAuthorization()
config = auth.getConfigObject()
falcon = FederatedConnections(auth_object=config)
AllowedResponses = [200, 201, 207, 400, 403, 404, 429]


class TestFederatedConnections:
    def test_all_code_paths(self):
        error_checks = True
        tests = {
            "PostFederatedConnectionsConfig": falcon.post_federated_connections_config(cluster_url="string",
                                                                                       connection_id="string",
                                                                                       view_token="string"),
            "DeleteFederatedConnectionsConfig": falcon.delete_federated_connections_config(connection_id="string"),
            "PatchFederatedConnectionsConfig": falcon.patch_federated_connections_config(connection_id="string",
                                                                                         cluster_url="string",
                                                                                         view_token="string"),
            "CreateFederatedConnection": falcon.create_federated_connection(appID="string", connection_description="string",
                connection_name="string", custom="string",
                enable_parser_selection="string",
                is_host_enrichment_enabled="string",
                is_user_enrichment_enabled="string",
                selected_ingest_sources="string",
                selected_parser="string",
                selected_plugin_config_id="string",
                selected_timezone="string",
                selected_vendor_name="string",
                selected_vendor_product_name="string"),
            "DeleteFederatedConnectionByID": falcon.delete_federated_connection(id="12345678"),
            "GetFederatedConnectionsByIDs": falcon.get_federated_connections(ids="12345678"),
            "QueryFederatedConnectionIDs": falcon.query_federated_connections(offset=1, limit=1, sort="string",
                filter="string"),
            "UpdateFederatedConnection": falcon.update_federated_connection(id="string", appID="string",
                connection_description="string",
                connection_name="string", custom="string",
                enable_parser_selection="string",
                is_host_enrichment_enabled="string",
                is_user_enrichment_enabled="string",
                selected_ingest_sources="string",
                selected_parser="string",
                selected_plugin_config_id="string",
                selected_timezone="string",
                selected_vendor_name="string",
                selected_vendor_product_name="string"),
        }
        for key in tests:
            if tests[key]["status_code"] not in AllowedResponses:
                error_checks = False
        assert error_checks
