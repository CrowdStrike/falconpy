"""Internal payload handling library - NGSIEM.

 _______                        __ _______ __        __ __
|   _   .----.-----.--.--.--.--|  |   _   |  |_.----|__|  |--.-----.
|.  1___|   _|  _  |  |  |  |  _  |   1___|   _|   _|  |    <|  -__|
|.  |___|__| |_____|________|_____|____   |____|__| |__|__|__|_____|
|:  1   |                         |:  1   |
|::.. . |   CROWDSTRIKE FALCON    |::.. . |    FalconPy
`-------'                         `-------'

OAuth2 API - Customer SDK

This is free and unencumbered software released into the public domain.

Anyone is free to copy, modify, publish, use, compile, sell, or
distribute this software, either in source code form or as a compiled
binary, for any purpose, commercial or non-commercial, and by any
means.

In jurisdictions that recognize copyright laws, the author or authors
of this software dedicate any and all copyright interest in the
software to the public domain. We make this dedication for the benefit
of the public at large and to the detriment of our heirs and
successors. We intend this dedication to be an overt act of
relinquishment in perpetuity of all present and future rights to this
software under copyright law.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR
OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE,
ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR
OTHER DEALINGS IN THE SOFTWARE.

For more information, please refer to <https://unlicense.org>
"""
from typing import Dict, List, Union


def ngsiem_search_payload(passed_keywords: dict) -> Dict[str, Union[str, bool, int, dict]]:
    """Generate a properly formatted NGSIEM search payload.

    {
        "allowEventSkipping": boolean,
        "arguments": {},
        "around": {
            "eventId": "string",
            "numberOfEventsAfter": integer,
            "numberOfEventsBefore": integer,
            "timestamp": integer
        },
        "autobucketCount": integer,
        "end": "string",
        "ingestEnd": "string",
        "ingestStart": "string",
        "isLive": boolean,
        "queryString": "string",
        "start": "string",
        "timeZone": "string",
        "timeZoneOffsetMinutes": integer,
        "useIngestTime": boolean
    }
    """
    key_map = {
        "allow_event_skipping": "allowEventSkipping",
        "autobucket_count": "autobucketCount",
        "ingest_end": "ingestEnd",
        "ingest_start": "ingestStart",
        "is_live": "isLive",
        "query_string": "queryString",
        "timezone": "timeZone",
        "timezone_offset_minutes": "timeZoneOffsetMinutes",
        "use_ingest_time": "useIngestTime"
    }
    returned: dict = {}
    bool_int_keys = ["allow_event_skipping", "is_live", "use_ingest_time", "autobucket_count",
                     "timezone_offset_minutes"
                     ]
    keys = ["arguments", "around", "end", "ingest_end", "ingest_start", "query_string", "start",
            "timezone"
            ]
    for key in keys:
        if passed_keywords.get(key, None):
            keystr = key_map[key] if key in key_map else key
            returned[keystr] = passed_keywords.get(key, None)
    for key in bool_int_keys:
        if passed_keywords.get(key, None) is not None:
            keystr = key_map[key] if key in key_map else key
            returned[keystr] = passed_keywords.get(key, None)

    return returned


def ngsiem_parser_payload(passed_keywords: dict) -> Dict[str, Union[str, list]]:
    """Craft a properly formatted parser payload.

    {
        "fields_to_be_removed_before_parsing": [
            "string"
        ],
        "fields_to_tag": [
            "string"
        ],
        "name": "string",
        "id": "string",
        "repository": "string",
        "script": "string",
        "test_cases": [
            {
                "event": {
                    "raw_string": "string"
                },
                "output_assertions": [
                    {
                        "assertions": {
                            "fields_have_values": [
                                {
                                    "expected_value": "string",
                                    "field_name": "string"
                                }
                            ],
                            "fields_not_present": [
                                "string"
                            ]
                        },
                        "output_event_index": 0
                    }
                ]
            }
        ]
    }
    """
    returned: dict = {}
    keys = ["fields_to_be_removed_before_parsing", "fields_to_tag", "name", "repository", "script",
            "test_cases", "id"
            ]
    list_keys = ["fields_to_be_removed_before_parsing", "fields_to_tag"]
    for key in keys:
        if passed_keywords.get(key, None):
            keyval = passed_keywords.get(key, None)
            if key in list_keys and isinstance(keyval, str):
                keyval = keyval.split(",")
            returned[key] = keyval

    return returned


def ngsiem_auto_update_policy_payload(passed_keywords: dict) -> Dict[str, str]:
    """Create a properly formatted parser auto update policy payload.

    {
        "autoupdate_policy": "string",
        "reason": "string"
    }
    """
    returned: dict = {}
    keys = ["autoupdate_policy", "reason"]
    for key in keys:
        if passed_keywords.get(key, None):
            returned[key] = passed_keywords.get(key, None)

    return returned


def ngsiem_install_parser_payload(passed_keywords: dict) -> Dict[str, str]:
    """Create a properly formatted install parser payload.

    {
        "parser_id": "string",
        "version": "string"
    }
    """
    returned: dict = {}
    keys = ["parser_id", "version"]
    for key in keys:
        if passed_keywords.get(key, None):
            returned[key] = passed_keywords.get(key, None)

    return returned


def ngsiem_bulk_install_parsers_payload(passed_keywords: dict) -> Dict[str, List[dict]]:
    """Create a properly formatted bulk install parsers payload.

    {
        "parsers": [
            {
                "parser_id": "string",
                "version": "string"
            }
        ]
    }
    """
    returned: dict = {}
    if passed_keywords.get("parsers", None) is not None:
        returned["parsers"] = passed_keywords["parsers"]

    return returned


def ngsiem_connector_config_payload(passed_keywords: dict) -> Dict[str, Union[str, dict]]:
    """Create a properly formatted connector config payload.

    {
        "config": {
            "auth": {},
            "name": "string",
            "params": {}
        },
        "connector_id": "string"
    }
    """
    returned: dict = {}
    keys = ["config", "connector_id"]
    for key in keys:
        if passed_keywords.get(key, None):
            returned[key] = passed_keywords.get(key, None)

    return returned


def ngsiem_clone_parser_payload(passed_keywords: dict) -> Dict[str, str]:
    """Create a properly formatted clone parser payload.

    {
        "new_name": "string",
        "source_id": "string"
    }
    """
    returned: dict = {}
    keys = ["new_name", "source_id"]
    for key in keys:
        if passed_keywords.get(key, None):
            returned[key] = passed_keywords.get(key, None)

    return returned


def ngsiem_data_connection_payload(passed_keywords: dict) -> Dict[str, Union[str, bool, dict, list]]:
    """Create data connection payload.

    {
        "config": {
            "auth": {},
            "name": "string",
            "params": {}
        },
        "config_id": "string",
        "connector_id": "string",
        "connector_type": "string",
        "custom": {
            "additionalProp1": "string"
        },
        "description": "string",
        "enable_host_enrichment": true,
        "enable_user_enrichment": true,
        "log_sources": [
            "string"
        ],
        "name": "string",
        "parser": "string",
        "vendor_name": "string",
        "vendor_product_name": "string"
    }
    """
    returned: dict = {}
    keys = ["config", "config_id", "connector_id", "connector_type", "custom", "description",
            "enable_host_enrichment", "enable_user_enrichment", "log_sources", "name",
            "parser", "vendor_name", "vendor_product_name"
            ]
    list_keys = ["log_sources"]
    bool_keys = ["enable_host_enrichment", "enable_user_enrichment"]
    for key in keys:
        keyval = passed_keywords.get(key, None)
        # Boolean keys must keep False, other keys are only added when truthy
        if keyval or (key in bool_keys and keyval is not None):
            if key in list_keys and isinstance(keyval, str):
                keyval = keyval.split(",")
            returned[key] = keyval

    return returned


def bulk_create_dashboards_from_template_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a BulkCreateDashboardsFromTemplate request.

    {
        "dashboard_items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["dashboard_items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_create_lookup_files_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a BulkCreateLookupFiles request.

    {
        "lookup_files": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["lookup_files", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_create_saved_queries_from_template_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a BulkCreateSavedQueriesFromTemplate request.

    {
        "saved_query_items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["saved_query_items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_update_dashboards_from_template_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a BulkUpdateDashboardsFromTemplate request.

    {
        "dashboard_items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["dashboard_items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_update_lookup_files_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a BulkUpdateLookupFiles request.

    {
        "lookup_files": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["lookup_files", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_update_saved_queries_from_template_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a BulkUpdateSavedQueriesFromTemplate request.

    {
        "saved_query_items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["saved_query_items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def create_parser_extension_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a CreateParserExtension request.

    {
        "base_parser_id": "string",
        "extension_name": "string",
        "parser_id": "string",
        "post_processing_script": "string",
        "pre_processing_script": "string",
        "test_cases": [
            "string"
        ]
    }
    """
    returned_payload = {}
    keys = ["base_parser_id", "extension_name", "parser_id", "post_processing_script", "pre_processing_script", "test_cases"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def update_parser_extension_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a UpdateParserExtension request.

    {
        "extension_id": "string",
        "post_processing_script": "string",
        "pre_processing_script": "string",
        "test_cases": [
            "string"
        ]
    }
    """
    returned_payload = {}
    keys = ["extension_id", "post_processing_script", "pre_processing_script", "test_cases"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def add_dashboard_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a addDashboardLabels request.

    {
        "id": "string",
        "labels": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["id", "labels", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def add_file_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a addFileLabels request.

    {
        "filename": "string",
        "labels": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["filename", "labels", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def add_saved_query_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a addSavedQueryLabels request.

    {
        "id": "string",
        "labels": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["id", "labels", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_add_dashboard_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a bulkAddDashboardLabels request.

    {
        "items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_add_lookup_file_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a bulkAddLookupFileLabels request.

    {
        "items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_add_saved_query_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a bulkAddSavedQueryLabels request.

    {
        "items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_remove_dashboard_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a bulkRemoveDashboardLabels request.

    {
        "items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_remove_lookup_file_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a bulkRemoveLookupFileLabels request.

    {
        "items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_remove_saved_query_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a bulkRemoveSavedQueryLabels request.

    {
        "items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_update_dashboard_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a bulkUpdateDashboardLabels request.

    {
        "items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_update_lookup_file_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a bulkUpdateLookupFileLabels request.

    {
        "items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_update_saved_query_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a bulkUpdateSavedQueryLabels request.

    {
        "items": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["items", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def update_dashboard_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a updateDashboardLabels request.

    {
        "id": "string",
        "labels": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["id", "labels", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def update_file_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a updateFileLabels request.

    {
        "filename": "string",
        "labels": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["filename", "labels", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def update_saved_query_labels_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a updateSavedQueryLabels request.

    {
        "id": "string",
        "labels": [
            "string"
        ],
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["id", "labels", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_create_persisted_aggregations_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a BulkCreatePersistedAggregations request.

    {
        "items": [
            "string"
        ]
    }
    """
    returned_payload = {}
    keys = ["items"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def bulk_update_persisted_aggregations_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a BulkUpdatePersistedAggregations request.

    {
        "items": [
            "string"
        ]
    }
    """
    returned_payload = {}
    keys = ["items"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def create_persisted_aggregation_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a CreatePersistedAggregation request.

    {
        "description": "string",
        "destination": "string",
        "enabled": true,
        "labels": [
            "string"
        ],
        "name": "string",
        "query_ownership_type": "string",
        "query_string": "string",
        "schedule": {
            "backfill_amount": 0,
            "backfill_unit": "string",
            "interval": "string",
            "offset_seconds": 0,
            "timestamp_type": "string"
        },
        "search_domain": "string",
        "static_fields": [
            "string"
        ],
        "tag": "string"
    }
    """
    returned_payload = {}
    keys = [
        "description",
        "destination",
        "enabled",
        "labels",
        "name",
        "query_ownership_type",
        "query_string",
        "rollupable",
        "schedule",
        "search_domain",
        "static_fields",
        "tag"
    ]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    schedule_keys = ["backfill_amount", "backfill_unit", "interval", "offset_seconds", "timestamp_type"]
    if "schedule" not in returned_payload:
        returned_payload["schedule"] = {}
    for key in schedule_keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload["schedule"][key] = passed_keywords.get(key)

    return returned_payload


def rollback_parser_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a RollbackParser request.

    {
        "parser_id": "string",
        "target_version": "string"
    }
    """
    returned_payload = {}
    keys = ["parser_id", "target_version"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def update_persisted_aggregation_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a UpdatePersistedAggregation request.

    {
        "description": "string",
        "enabled": true,
        "id": "string",
        "labels": [
            "string"
        ],
        "name": "string",
        "search_domain": "string"
    }
    """
    returned_payload = {}
    keys = ["description", "enabled", "id", "labels", "name", "search_domain"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def create_scheduled_report_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a CreateScheduledReport request.

    {
        "dashboard_id": "string",
        "description": "string",
        "enabled": true,
        "labels": [
            "string"
        ],
        "layout": {
            "footer_show_page_numbers": true,
            "max_number_of_rows": 0,
            "paper_layout": "string",
            "paper_orientation": "string",
            "paper_size": "string",
            "show_description": true,
            "show_export_date": true,
            "show_parameters": true,
            "show_title_frontpage": true,
            "show_title_header": true
        },
        "name": "string",
        "parameters": [
            "string"
        ],
        "password": "string",
        "recipients": [
            "string"
        ],
        "schedule": {
            "cron_expression": "string",
            "end_date": 0,
            "start_date": 0,
            "time_zone": "string"
        },
        "time_interval_from": "string",
        "view_name": "string"
    }
    """
    returned_payload = {}
    keys = [
        "dashboard_id",
        "description",
        "enabled",
        "labels",
        "layout",
        "name",
        "parameters",
        "password",
        "recipients",
        "schedule",
        "time_interval_from",
        "view_name"
    ]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    layout_keys = [
        "footer_show_page_numbers",
        "max_number_of_rows",
        "paper_layout",
        "paper_orientation",
        "paper_size",
        "show_description",
        "show_export_date",
        "show_parameters",
        "show_title_frontpage",
        "show_title_header"
    ]
    if "layout" not in returned_payload:
        returned_payload["layout"] = {}
    for key in layout_keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload["layout"][key] = passed_keywords.get(key)

    schedule_keys = ["cron_expression", "end_date", "start_date", "time_zone"]
    if "schedule" not in returned_payload:
        returned_payload["schedule"] = {}
    for key in schedule_keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload["schedule"][key] = passed_keywords.get(key)

    return returned_payload


def update_scheduled_report_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a UpdateScheduledReport request.

    {
        "dashboard_id": "string",
        "description": "string",
        "enabled": true,
        "id": "string",
        "labels": [
            "string"
        ],
        "layout": {
            "footer_show_page_numbers": true,
            "max_number_of_rows": 0,
            "paper_layout": "string",
            "paper_orientation": "string",
            "paper_size": "string",
            "show_description": true,
            "show_export_date": true,
            "show_parameters": true,
            "show_title_frontpage": true,
            "show_title_header": true
        },
        "name": "string",
        "parameters": [
            "string"
        ],
        "password": "string",
        "recipients": [
            "string"
        ],
        "schedule": {
            "cron_expression": "string",
            "end_date": 0,
            "start_date": 0,
            "time_zone": "string"
        },
        "time_interval_from": "string",
        "view_name": "string"
    }
    """
    returned_payload = {}
    keys = [
        "dashboard_id",
        "description",
        "enabled",
        "id",
        "labels",
        "layout",
        "name",
        "parameters",
        "password",
        "recipients",
        "schedule",
        "time_interval_from",
        "view_name"
    ]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    layout_keys = [
        "footer_show_page_numbers",
        "max_number_of_rows",
        "paper_layout",
        "paper_orientation",
        "paper_size",
        "show_description",
        "show_export_date",
        "show_parameters",
        "show_title_frontpage",
        "show_title_header"
    ]
    if "layout" not in returned_payload:
        returned_payload["layout"] = {}
    for key in layout_keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload["layout"][key] = passed_keywords.get(key)

    schedule_keys = ["cron_expression", "end_date", "start_date", "time_zone"]
    if "schedule" not in returned_payload:
        returned_payload["schedule"] = {}
    for key in schedule_keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload["schedule"][key] = passed_keywords.get(key)

    return returned_payload


def create_enrollment_token_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a CreateEnrollmentToken request.

    {
        "config_id": "string",
        "expires_at": "string",
        "name": "string"
    }
    """
    returned_payload = {}
    keys = ["config_id", "expires_at", "name"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload


def update_enrollment_tokens_payload(passed_keywords: dict) -> dict:
    """Create a properly formatted payload for a UpdateEnrollmentTokens request.

    {
        "config_id": "string"
    }
    """
    returned_payload = {}
    keys = ["config_id"]
    for key in keys:
        if passed_keywords.get(key, None) is not None:
            returned_payload[key] = passed_keywords.get(key)

    return returned_payload
