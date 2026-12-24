"""
test_ngsiem.py - This class tests the NGSIEM service class
"""
import os
import sys
from requests import Response

# Authentication via the test_authorization.py
from tests import test_authorization as Authorization
# Import our sibling src folder into the path
sys.path.append(os.path.abspath('src'))
# Classes to test - manually imported from sibling folder
from falconpy import NGSIEM
from falconpy._payload import (
    ngsiem_connector_config_payload,
    ngsiem_data_connection_payload,
    ngsiem_auto_update_policy_payload,
    ngsiem_install_parser_payload,
    ngsiem_bulk_install_parsers_payload,
    ngsiem_clone_parser_payload,
)

auth = Authorization.TestAuthorization()
config = auth.getConfigObject()
falcon = NGSIEM(auth_object=config)
AllowedResponses = [200, 201, 400, 403, 404, 406, 429]  # Temp allow 403, 406


class TestNGSIEM:
    def run_all_tests(self):
        test_search = {
            #"showQueryEventDistribution" : True,
            "isLive" : False,
            "start" : "1d",
            "queryString" : "#event_simpleName=*"
            }
        error_checks = True
        search_id = "bob"
        tests = {
            "UploadLookupV1" : falcon.upload_file(repository="search-all", lookup_file="tests/testfile.csv"),
            "UploadLookupV1" : falcon.upload_file(repository="search-all", lookup_file="tests/testfile.json"),
            "UploadLookupV1" : falcon.upload_file(repository="search-all", file="tests/testfile.json"),
            "GetLookupFromPackageWithNamespaceV1": falcon.get_file_from_package_with_namespace(repository="search-all",
                                                                                               filename="manny",
                                                                                               package="moe",
                                                                                               namespace="jack"
                                                                                               ),
            "GetLookupFromPackageV1": falcon.get_file_from_package(repository="search-all",
                                                                   filename="manny",
                                                                   package="moe"
                                                                   ),
            "StartSearchV1": falcon.start_search(repository="search-all", search=test_search, is_live=False, start="1d", timezone_offset_minutes=0),
            "StartSearchV1B": falcon.start_search(repository="search-all", query_string="#event_simpleName=*", is_live=False, start="1d", timezone_offset_minutes=0),
            "BulkCreateDashboardsFromTemplate": falcon.bulk_create_dashboards_from_template(dashboard_items="string",
                search_domain="string"),
            "BulkCreateLookupFiles": falcon.bulk_create_lookup_files(lookup_files="string", search_domain="string"),
            "BulkCreateSavedQueriesFromTemplate": falcon.bulk_create_saved_queries_from_template(saved_query_items="string",
                search_domain="string"),
            "BulkGetLookupFiles": falcon.bulk_get_lookup_files(filename=["string"], search_domain="string"),
            "BulkUpdateDashboardsFromTemplate": falcon.bulk_update_dashboards_from_template(dashboard_items="string",
                search_domain="string"),
            "BulkUpdateLookupFiles": falcon.bulk_update_lookup_files(lookup_files="string", search_domain="string"),
            "BulkUpdateSavedQueriesFromTemplate": falcon.bulk_update_saved_queries_from_template(saved_query_items="string",
                search_domain="string"),
            "CreateParserExtension": falcon.create_parser_extension(base_parser_id="string", extension_name="string",
                parser_id="string", post_processing_script="string",
                pre_processing_script="string", test_cases="string"),
            "UpdateParserExtension": falcon.update_parser_extension(extension_id="string", post_processing_script="string",
                pre_processing_script="string", test_cases="string"),
            "addDashboardLabels": falcon.add_dashboard_labels(id="string", labels="string", search_domain="string"),
            "addFileLabels": falcon.add_file_labels(filename="string", labels="string", search_domain="string"),
            "addSavedQueryLabels": falcon.add_saved_query_labels(id="string", labels="string", search_domain="string"),
            "bulkAddDashboardLabels": falcon.bulk_add_dashboard_labels(items="string", search_domain="string"),
            "bulkAddLookupFileLabels": falcon.bulk_add_lookup_file_labels(items="string", search_domain="string"),
            "bulkAddSavedQueryLabels": falcon.bulk_add_saved_query_labels(items="string", search_domain="string"),
            "bulkRemoveDashboardLabels": falcon.bulk_remove_dashboard_labels(items="string", search_domain="string"),
            "bulkRemoveLookupFileLabels": falcon.bulk_remove_lookup_file_labels(items="string", search_domain="string"),
            "bulkRemoveSavedQueryLabels": falcon.bulk_remove_saved_query_labels(items="string", search_domain="string"),
            "bulkUpdateDashboardLabels": falcon.bulk_update_dashboard_labels(items="string", search_domain="string"),
            "bulkUpdateLookupFileLabels": falcon.bulk_update_lookup_file_labels(items="string", search_domain="string"),
            "bulkUpdateSavedQueryLabels": falcon.bulk_update_saved_query_labels(items="string", search_domain="string"),
            "removeDashboardLabels": falcon.remove_dashboard_labels(),
            "removeFileLabels": falcon.remove_file_labels(),
            "removeSavedQueryLabels": falcon.remove_saved_query_labels(),
            "updateDashboardLabels": falcon.update_dashboard_labels(id="string", labels="string", search_domain="string"),
            "updateFileLabels": falcon.update_file_labels(filename="string", labels="string", search_domain="string"),
            "updateSavedQueryLabels": falcon.update_saved_query_labels(id="string", labels="string", search_domain="string"),
            "BulkCreatePersistedAggregations": falcon.bulk_create_persisted_aggregations(items="string"),
            "BulkUpdatePersistedAggregations": falcon.bulk_update_persisted_aggregations(items="string"),
            "CreatePersistedAggregation": falcon.create_persisted_aggregation(description="string", destination="string",
                enabled="string", labels="string",
                name="string", query_ownership_type="string",
                query_string="string", search_domain="string",
                static_fields="string", tag="string",
                backfill_amount="string",
                backfill_unit="string", interval="string",
                offset_seconds="string",
                timestamp_type="string"),
            "DeletePersistedAggregation": falcon.delete_persisted_aggregation(ids=["string"], search_domain="string"),
            "GetParserRollbackOptions": falcon.get_parser_rollback_options(parser_id="string"),
            "GetPersistedAggregation": falcon.get_persisted_aggregation(ids="string", search_domain="string"),
            "ListPersistedAggregations": falcon.list_persisted_aggregations(limit="string", offset="string", filter="string",
                search_domain="string"),
            "RollbackParser": falcon.rollback_parser(parser_id="string", target_version="string"),
            "UpdatePersistedAggregation": falcon.update_persisted_aggregation(description="string", enabled="string",
                id="string", labels="string", name="string",
                search_domain="string"),
            "CreateScheduledReport": falcon.create_scheduled_report(dashboard_id="string", description="string",
                enabled="string", labels="string", name="string",
                parameters="string", password="string",
                recipients="string", time_interval_from="string",
                view_name="string", footer_show_page_numbers="string",
                max_number_of_rows="string", paper_layout="string",
                paper_orientation="string", paper_size="string",
                show_description="string", show_export_date="string",
                show_parameters="string", show_title_frontpage="string",
                show_title_header="string", cron_expression="string",
                end_date="string", start_date="string",
                time_zone="string"),
            "DeleteScheduledReport": falcon.delete_scheduled_report(ids=["string"], search_domain="string"),
            "GetScheduledReport": falcon.get_scheduled_report(ids=["string"], search_domain="string"),
            "ListScheduledReports": falcon.query_scheduled_reports(limit="string", offset="string", filter="string",
                view_name="string"),
            "UpdateScheduledReport": falcon.update_scheduled_report(dashboard_id="string", description="string",
                enabled="string", id="string", labels="string",
                name="string", parameters="string", password="string",
                recipients="string", time_interval_from="string",
                view_name="string", footer_show_page_numbers="string",
                max_number_of_rows="string", paper_layout="string",
                paper_orientation="string", paper_size="string",
                show_description="string", show_export_date="string",
                show_parameters="string", show_title_frontpage="string",
                show_title_header="string", cron_expression="string",
                end_date="string", start_date="string",
                time_zone="string"),
            "CreateEnrollmentToken": falcon.create_enrollment_token(config_id="string", expires_at="string", name="string"),
            "DeleteEnrollmentTokens": falcon.delete_enrollment_tokens(ids="12345678"),
            "GetEnrollmentTokenEntities": falcon.get_enrollment_token_entities(ids="12345678"),
            "GetEnrollmentTokenIDs": falcon.get_enrollment_token_ids(limit="string", offset="string"),
            "GetFleetConfigurationEntities": falcon.get_fleet_configuration_entities(ids="12345678"),
            "GetFleetConfigurationIDs": falcon.get_fleet_configuration_ids(limit="string", offset="string"),
            "GetParserDependencies": falcon.get_parser_dependencies(ids="string", name="string"),
            "ListEnrollmentTokens": falcon.list_enrollment_tokens(limit="string", offset="string"),
            "ListFleetConfigurations": falcon.list_fleet_configurations(limit="string", offset="string"),
            "UpdateEnrollmentTokens": falcon.update_enrollment_tokens(ids=["string"], config_id="string"),
        }
        for key in tests:
            if tests[key]["status_code"] not in AllowedResponses:
                error_checks = False
            else:
                if key == "StartSearchV1":
                    search_id = tests[key]["resources"].get("id", None)

        follow_up_tests = {
            "GetSearchStatusV1": falcon.get_search_status(repository="search-all", search_id=search_id),
            "GetSearchStatusV1-id": falcon.get_search_status(repository="search-all", id=search_id),
            "StopSearchV1-search_id": falcon.stop_search(repository="search-all", search_id=search_id),
            "StopSearchV1-id": falcon.stop_search(repository="search-all", id=search_id)
        }
        for follow_key in follow_up_tests:
            if follow_up_tests[follow_key]["status_code"] not in AllowedResponses:
                error_checks = False

        fail_tests = {
            "UploadLookupV1-fail": falcon.upload_file(repository="search-all", lookup_file="tests/badfile.csv"),
            "UploadLookupV1-fail1": falcon.upload_file(repository="search-all", file="tests/badfile.csv"),
            "UploadLookupV1-fail2": falcon.upload_file(repository="search-all"),
            "GetLookupV1-fail": falcon.get_file(),
            "GetLookupFromPackageWithNamespaceV1Fail": falcon.get_file_from_package_with_namespace(),
            "GetLookupFromPackageV1-fail": falcon.get_file_from_package(filename="manny",
                                                                        package="moe"
                                                                        ),
            "StartSearchV1-fail": falcon.start_search(search=test_search, is_live=False, start="1d", timezone_offset_minutes=0),
            "GetSearchStatusV1-fail": falcon.get_search_status(repository="search-all"),
            "StopSearchV1-fail": falcon.stop_search(repository="search-all")
        }
        for key in fail_tests:
            if fail_tests[key]["status_code"] != 500:
                error_checks = False
        # Test lookup file download
        # try:
        # Expanding result so we can retrieve the status code from a binary response
        binary_download_test = falcon.get_file(repository="search-all", filename="testfile.csv", expand_result=True)[0]
        # except Exception:
        #     pytest.skip("Skipping on failure")
        if binary_download_test not in AllowedResponses:
            error_checks = False
        # if not error_checks:
        #     pytest.skip("Skipping on failure")  # Skip on failure for now
        # Stream test
        result = falcon.get_file_from_package_with_namespace(repository="search-all",
                                                             filename="manny",
                                                             package="moe",
                                                             namespace="jack",
                                                             stream=True
                                                             )
        if not isinstance(result, Response):
            if result.status_code not in AllowedResponses:
                error_checks = False
        test_db = open("tests/test_dashboard.yml", "r", encoding="utf-8").read()
        more_tests = {
            "GetDashboardTemplate": falcon.get_dashboard_template(ids="12345678"),
            "CreateDashboardFromTemplate": falcon.create_dashboard_from_template(search_domain="all", name="whatever", yaml_template=test_db),
            "CreateDashboardFromTemplateFail": falcon.create_dashboard_from_template(search_domain="all", name="whatever"),
            "UpdateDashboardFromTemplate": falcon.update_dashboard_from_template(search_domain="all", name="whatever", yaml_template=test_db),
            "UpdateDashboardFromTemplateFail": falcon.update_dashboard_from_template(search_domain="all", name="whatever"),
            "DeleteDashboard": falcon.delete_dashboard(ids="12345678"),
            "GetLookupFile": falcon.get_lookup_file(ids="12345678"),
            "CreateLookupFile": falcon.create_lookup_file(search_domain="all", filename="testfile.yml", file=test_db),
            "CreateLookupFileFail": falcon.create_lookup_file(search_domain="all", filename="testfile.yml"),
            "UpdateLookupFile": falcon.update_lookup_file(search_domain="all", filename="testfile.yml", file=test_db),
            "UpdateLookupFileFail": falcon.update_lookup_file(search_domain="all", filename="testfile.yml"),
            "DeleteLookupFile": falcon.delete_lookup_file(ids="12345678"),
            "CloneParser": falcon.clone_parser(new_name="cloned-parser", source_id="12345678"),
            "CloneParserBody": falcon.clone_parser(body={"new_name": "cloned-parser", "source_id": "12345678"}),
            "TestParserFromTemplate": falcon.test_parser_from_template(yaml_template=test_db),
            "TestParserFromTemplateFail": falcon.test_parser_from_template(),
            "GetParserTemplate": falcon.get_parser_template(ids="12345678"),
            "CreateParserFromTemplate": falcon.create_parser_from_template(repository="whatever", name="whatever", yaml_template=test_db),
            "CreateParserFromTemplateFail": falcon.create_parser_from_template(repository="whatever", name="whatever"),
            "UpdateParserFromTemplate": falcon.update_parser_from_template(repository="whatever", ids="12345678", yaml_template=test_db),
            "UpdateParserFromTemplateFail": falcon.update_parser_from_template(repository="whatever", ids="12345678"),
            "GetParser": falcon.get_parser(ids="12345678"),
            "CreateParser": falcon.create_parser(script=test_db, repository="whatever", fields_to_tag="bob,larry"),
            "UpdateParser": falcon.update_parser(script=test_db, repository="whatever", fields_to_tag="bob,larry", id="12345678"),
            "DeleteParser": falcon.delete_parser(ids="12345678"),
            "UpdateParserAutoUpdatePolicy": falcon.update_parser_auto_update_policy(
                autoupdate_policy="on",
                reason="Enable auto updates"
            ),
            "InstallParser": falcon.install_parser(
                parser_id="12345678",
                version="1.0.0"
            ),
            "BulkInstallParsers": falcon.bulk_install_parsers(
                parsers=[{"parser_id": "12345678", "version": "1.0.0"}]
            ),
            "GetSavedQueryTemplate": falcon.get_saved_query_template(ids="12345678"),
            "CreateSavedQuery": falcon.create_saved_query(search_domain="all", yaml_template=test_db),
            "CreateSavedQueryFail": falcon.create_saved_query(search_domain="all"),
            "UpdateSavedQueryFromTemplate": falcon.update_saved_query_from_template(ids="12345678", search_domain="all", yaml_template=test_db),
            "UpdateSavedQueryFromTemplateFail": falcon.update_saved_query_from_template(ids="12345678", search_domain="all"),
            "DeleteSavedQuery": falcon.delete_saved_query(ids="12345678"),
            "ListDashboards": falcon.list_dashboards(limit="1"),
            "ListLookupFiles": falcon.list_lookup_files(limit="1"),
            "ListParsers": falcon.list_parsers(limit="1"),
            "ListParsersFiltered": falcon.list_parsers(limit="1", update_available="true", parser_type="ootb"),
            "ListSavedQueries": falcon.list_saved_queries(limit="1"),
            "UpdateLookupFileEntries": falcon.update_lookup_file_entries(search_domain="all", filename="testfile.csv", file=test_db, update_mode="append"),
            "UpdateLookupFileEntriesUpdate": falcon.update_lookup_file_entries(search_domain="all", filename="testfile.csv", file=test_db, update_mode="update", key_columns="id", ignore_case="false"),
            "UpdateLookupFileEntriesFail": falcon.update_lookup_file_entries(search_domain="all", filename="testfile.csv"),
            "ListDataConnections": falcon.list_data_connections(limit=10, offset=0),
            "ListDataConnectors": falcon.list_data_connectors(limit=10, offset=0),
            "GetProvisioningStatus": falcon.get_provisioning_status(ids="12345678"),
            "UpdateConnectionStatus": falcon.update_connection_status(ids="12345678", status="active"),
            "GetIngestToken": falcon.get_ingest_token(ids="12345678"),
            "RegenerateIngestToken": falcon.regenerate_ingest_token(ids="12345678"),
            "GetConnectionById": falcon.get_connection_by_id(ids="12345678"),
            "CreateDataConnection": falcon.create_data_connection(
                config={"name": "test", "auth": {}, "params": {}},
                config_id="12345678",
                connector_id="12345678",
                connector_type="test",
                description="test",
                enable_host_enrichment=True,
                enable_user_enrichment=True,
                log_sources=["test"],
                name="test",
                parser="test",
                vendor_name="test",
                vendor_product_name="test"
            ),
            "UpdateDataConnection": falcon.update_data_connection(
                ids="12345678",
                config={"name": "test", "auth": {}, "params": {}},
                config_id="12345678",
                description="test",
                enable_host_enrichment=True,
                enable_user_enrichment=True,
                name="test",
                parser="test"
            ),
            "DeleteDataConnection": falcon.delete_data_connection(ids="12345678"),
            "ListConnectorConfigs": falcon.list_connector_configs(ids="12345678"),
        }

        for test in more_tests:
            if more_tests[test]["status_code"] not in AllowedResponses:
                error_checks = False
                # print(more_tests[test])
                # print(f"{test} operation returned a {more_tests[test]['status_code']} status code")

        return error_checks

    def test_stop_search_parameter_handling(self):
        """Test that stop_search accepts both 'id' and 'search_id' parameters (Issue #1398)."""
        # Test with search_id parameter
        result_search_id = falcon.stop_search(repository="search-all", search_id="test-id-123")
        assert result_search_id["status_code"] in AllowedResponses

        # Test with id parameter (should also work)
        result_id = falcon.stop_search(repository="search-all", id="test-id-456")
        assert result_id["status_code"] in AllowedResponses

        # Test error case - missing search_id
        result_error = falcon.stop_search(repository="search-all")
        assert result_error["status_code"] == 500

    def test_get_search_status_pagination_aliases(self):
        """Test get_search_status accepts pythonic pagination_limit/pagination_offset aliases."""
        result = falcon.get_search_status(
            repository="search-all",
            search_id="test-id",
            pagination_limit=10,
            pagination_offset=0
        )
        assert result["status_code"] in AllowedResponses

    def test_all_functionality(self):
        assert self.run_all_tests() is True

class TestNGSIEMPayloadCoverage:
    """Cover _payload/_ngsiem.py gaps."""

    def test_ngsiem_connector_config_payload(self):
        """Cover connector_config_payload."""
        result = ngsiem_connector_config_payload({
            "config": {"auth": {}, "name": "test", "params": {}},
            "connector_id": "conn123"
        })
        assert result["config"]["name"] == "test"
        assert result["connector_id"] == "conn123"

    def test_ngsiem_connector_config_empty(self):
        """Cover empty input path."""
        result = ngsiem_connector_config_payload({})
        assert result == {}

    def test_ngsiem_data_connection_log_sources_string(self):
        """Cover log_sources string split."""
        result = ngsiem_data_connection_payload({
            "name": "test",
            "log_sources": "source1,source2,source3"
        })
        assert result["log_sources"] == ["source1", "source2", "source3"]

    def test_ngsiem_data_connection_log_sources_list(self):
        """Cover normal list path."""
        result = ngsiem_data_connection_payload({
            "name": "test",
            "log_sources": ["source1", "source2"]
        })
        assert result["log_sources"] == ["source1", "source2"]

    def test_ngsiem_auto_update_policy_payload(self):
        """Cover auto update policy payload."""
        result = ngsiem_auto_update_policy_payload({
            "autoupdate_policy": "on",
            "reason": "Enable updates"
        })
        assert result["autoupdate_policy"] == "on"
        assert result["reason"] == "Enable updates"

    def test_ngsiem_auto_update_policy_empty(self):
        """Cover empty auto update policy payload."""
        result = ngsiem_auto_update_policy_payload({})
        assert result == {}

    def test_ngsiem_install_parser_payload(self):
        """Cover install parser payload."""
        result = ngsiem_install_parser_payload({
            "parser_id": "abc123",
            "version": "1.0.0"
        })
        assert result["parser_id"] == "abc123"
        assert result["version"] == "1.0.0"

    def test_ngsiem_install_parser_empty(self):
        """Cover empty install parser payload."""
        result = ngsiem_install_parser_payload({})
        assert result == {}

    def test_ngsiem_bulk_install_parsers_payload(self):
        """Cover bulk install parsers payload."""
        parsers = [{"parser_id": "abc", "version": "1.0"}]
        result = ngsiem_bulk_install_parsers_payload({"parsers": parsers})
        assert result["parsers"] == parsers

    def test_ngsiem_bulk_install_parsers_empty(self):
        """Cover empty bulk install parsers payload."""
        result = ngsiem_bulk_install_parsers_payload({})
        assert result == {}

    def test_ngsiem_clone_parser_payload(self):
        """Cover clone parser payload."""
        result = ngsiem_clone_parser_payload({
            "new_name": "cloned-parser",
            "source_id": "abc123"
        })
        assert result["new_name"] == "cloned-parser"
        assert result["source_id"] == "abc123"

    def test_ngsiem_clone_parser_payload_empty(self):
        """Cover empty clone parser payload."""
        result = ngsiem_clone_parser_payload({})
        assert result == {}


class TestNGSIEMConnectorCoverage:
    """Cover ngsiem.py connector config operations."""

    def test_connector_config_operations(self):
        """Test create, patch, delete connector config operations."""
        error_checks = True

        tests = {
            "CreateConnectorConfig": falcon.create_connector_config(
                config={"auth": {}, "name": "test", "params": {}},
                connector_id="12345678"
            ),
            "PatchConnectorConfig": falcon.patch_connector_config(
                ids="12345678",
                config={"auth": {}, "name": "test", "params": {}},
                connector_id="12345678"
            ),
            "DeleteConnectorConfigs": falcon.delete_connector_configs(
                ids="12345678",
                connector_id="12345678"
            ),
        }
        for key in tests:
            if tests[key]["status_code"] not in AllowedResponses:
                error_checks = False
                # print(f"{key} returned {tests[key]['status_code']}")

        assert error_checks


class TestNGSIEMUploadCoverage:
    """Cover ngsiem.py upload_file response handling branches."""

    def test_upload_file_json_response(self, monkeypatch):
        """Cover upload_file when API returns Response with application/json content type (line 128)."""
        import falconpy.ngsiem as ngsiem_mod

        class FakeResponse(Response):
            def __init__(self):
                super().__init__()
                self.status_code = 200
                self.headers["Content-Type"] = "application/json"
                self._content = b'{"resources": ["file-id-123"]}'

            def json(self):
                return {"resources": ["file-id-123"]}

        monkeypatch.setattr(ngsiem_mod, "process_service_request", lambda **kw: FakeResponse())
        result = falcon.upload_file(repository="search-all", lookup_file="tests/testfile.csv")
        assert result["status_code"] == 200
        assert result["body"]["resources"] == ["file-id-123"]

    def test_upload_file_non_response(self, monkeypatch):
        """Cover upload_file when process_service_request returns a dict (line 133)."""
        import falconpy.ngsiem as ngsiem_mod

        error_dict = {"status_code": 403, "body": {"errors": [{"message": "forbidden"}]}, "headers": {}}
        monkeypatch.setattr(ngsiem_mod, "process_service_request", lambda **kw: error_dict)
        result = falcon.upload_file(repository="search-all", lookup_file="tests/testfile.csv")
        assert result["status_code"] == 403


class TestNGSIEMStartSearchBody:
    """Confirm start_search honors the documented body keyword. Closes #1491."""

    SEARCH = {"queryString": "#repo=fusion | head(1)", "start": "24h", "isLive": False}

    @staticmethod
    def _capture(monkeypatch):
        """Intercept process_service_request, recording the body it receives."""
        import falconpy.ngsiem as ngsiem_mod

        captured = {}

        def fake_request(**kwargs):
            captured.update(kwargs)
            return {"status_code": 200, "body": {"id": "job-1"}, "headers": {}}

        monkeypatch.setattr(ngsiem_mod, "process_service_request", fake_request)
        return captured

    def test_body_keyword_reaches_the_api(self, monkeypatch):
        """body= used to short-circuit into a local error without issuing a request."""
        captured = self._capture(monkeypatch)
        result = falcon.start_search(repository="search-all", body=self.SEARCH)
        assert captured["body"] == self.SEARCH
        assert result["status_code"] == 200

    def test_search_keyword_still_works(self, monkeypatch):
        """The pre-existing search= path must be unaffected."""
        captured = self._capture(monkeypatch)
        result = falcon.start_search(repository="search-all", search=self.SEARCH)
        assert captured["body"] == self.SEARCH
        assert result["status_code"] == 200

    def test_neither_keyword_still_errors(self, monkeypatch):
        """With no payload and no keywords, the local 500 is still correct."""
        self._capture(monkeypatch)
        result = falcon.start_search(repository="search-all")
        assert result["status_code"] == 500

    def test_payload_coverage(self):
        """Exercise nested payload builder branches."""
        falcon.create_persisted_aggregation(backfill_amount="string", backfill_unit="string", interval="string", offset_seconds="string", timestamp_type="string")
        falcon.create_scheduled_report(footer_show_page_numbers="string", max_number_of_rows="string", paper_layout="string", paper_orientation="string", paper_size="string", show_description="string", show_export_date="string", show_parameters="string", show_title_frontpage="string", show_title_header="string", cron_expression="string", end_date="string", start_date="string", time_zone="string")
        falcon.update_scheduled_report(footer_show_page_numbers="string", max_number_of_rows="string", paper_layout="string", paper_orientation="string", paper_size="string", show_description="string", show_export_date="string", show_parameters="string", show_title_frontpage="string", show_title_header="string", cron_expression="string", end_date="string", start_date="string", time_zone="string")
        assert True


class TestNGSIEMTemplateUploads:
    """Every NGSIEM method that uploads a YAML template sends it as a file part, with its form fields.

    Checks the encoded request body, not the keywords passed in: the API reads yaml_template only from a
    file part, and requests encodes a part with no filename as a plain form field.
    """

    def _sent(self, monkeypatch, method, **kwargs):
        """The request ``method`` would send, captured before it leaves the process."""
        import requests
        captured = {}

        def fake_send(session, request, **_kwargs):
            captured["request"] = request
            response = Response()
            response.status_code = 200
            response._content = b'{"meta": {}, "resources": [], "errors": []}'
            response.headers["Content-Type"] = "application/json"
            response.request = request
            return response

        monkeypatch.setattr(requests.Session, "send", fake_send)
        getattr(NGSIEM(access_token="offline-test"), method)(yaml_template=b"name: test\n", **kwargs)
        return captured["request"].body

    def test_template_uploads_are_file_parts(self, monkeypatch):
        """yaml_template carries a filename in every template upload."""
        calls = {
            "create_dashboard_from_template": {"search_domain": "all", "name": "d"},
            "update_dashboard_from_template": {"search_domain": "all", "ids": "abc"},
            "create_saved_query": {"search_domain": "all"},
            "update_saved_query_from_template": {"search_domain": "all", "ids": "abc"},
            "test_parser_from_template": {},
            "create_parser_from_template": {"repository": "r", "name": "p"},
            "update_parser_from_template": {"repository": "r", "ids": "abc"},
        }
        for method, kwargs in calls.items():
            body = self._sent(monkeypatch, method, **kwargs)
            assert b'name="yaml_template"; filename="' in body, method

    def test_updates_send_the_object_id(self, monkeypatch):
        """Both template updates identify the object by ids, as the API expects."""
        for method in ("update_dashboard_from_template", "update_saved_query_from_template"):
            body = self._sent(monkeypatch, method, search_domain="all", ids="abc123")
            assert b'name="ids"\r\n\r\nabc123' in body, method

    def test_parser_test_sends_schema_validation(self, monkeypatch):
        """schema_validation_enabled reaches the API as a form field."""
        body = self._sent(monkeypatch, "test_parser_from_template", schema_validation_enabled=True)
        assert b'name="schema_validation_enabled"\r\n\r\ntrue' in body


class TestNGSIEMDataConnectionBooleans:
    """Confirm False booleans are sent in the data connection payload."""

    @staticmethod
    def _capture(monkeypatch):
        """Intercept process_service_request, recording the body it receives."""
        import falconpy.ngsiem as ngsiem_mod

        captured = {}

        def fake_request(**kwargs):
            captured.update(kwargs)
            return {"status_code": 200, "body": {}, "headers": {}}

        monkeypatch.setattr(ngsiem_mod, "process_service_request", fake_request)
        return captured

    def test_false_is_sent(self, monkeypatch):
        """A False enrichment flag must reach the API instead of being dropped."""
        captured = self._capture(monkeypatch)
        falcon.create_data_connection(name="conn", enable_host_enrichment=False, enable_user_enrichment=False)
        assert captured["body"] == {"name": "conn", "enable_host_enrichment": False, "enable_user_enrichment": False}

    def test_true_is_sent(self, monkeypatch):
        """A True enrichment flag is still sent."""
        captured = self._capture(monkeypatch)
        falcon.create_data_connection(name="conn", enable_host_enrichment=True, enable_user_enrichment=True)
        assert captured["body"] == {"name": "conn", "enable_host_enrichment": True, "enable_user_enrichment": True}

    def test_omitted_stays_omitted(self, monkeypatch):
        """Flags that are not passed are not added to the payload, and empty strings are still dropped."""
        captured = self._capture(monkeypatch)
        falcon.create_data_connection(name="conn", description="", log_sources="a,b")
        assert captured["body"] == {"name": "conn", "log_sources": ["a", "b"]}
