"""Internal API endpoint constant library.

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
# pylint: disable=C0302

_ngsiem_endpoints = [
  [
    "UploadLookupV1",
    "POST",
    "/humio/api/v1/repositories/{repository}/files",
    "Upload file to NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Name of the view or repository (search domain) that holds the lookup file.\n\nCommon "
        "views for lookup files, with their name in Advanced Event Search in parentheses:\n  search-all (All)  "
        "investigate_view (Falcon)  third-party (Third Party)  falcon_for_it_view (IT Automation)  audit_view (Query "
        "Audit)\n\nThe event_search_all view is deprecated and should not be used, use search-all instead. The views "
        "available depend on the subscriptions and permissions of the API client. Other repositories may also be "
        "available based on customer-specific configuration.",
        "name": "repository",
        "in": "path",
        "required": True
      },
      {
        "type": "file",
        "description": "file to upload",
        "name": "file",
        "in": "formData",
        "required": True
      }
    ]
  ],
  [
    "GetLookupV1",
    "GET",
    "/humio/api/v1/repositories/{repository}/files/{filename}",
    "Download lookup file from NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Name of the view or repository (search domain) that holds the lookup file.\n\nCommon "
        "views for lookup files, with their name in Advanced Event Search in parentheses:\n  search-all (All)  "
        "investigate_view (Falcon)  third-party (Third Party)  falcon_for_it_view (IT Automation)  audit_view (Query "
        "Audit)\n\nThe event_search_all view is deprecated and should not be used, use search-all instead. The views "
        "available depend on the subscriptions and permissions of the API client. Other repositories may also be "
        "available based on customer-specific configuration.",
        "name": "repository",
        "in": "path",
        "required": True
      },
      {
        "type": "string",
        "description": "name of lookup file",
        "name": "filename",
        "in": "path",
        "required": True
      }
    ]
  ],
  [
    "GetLookupFromPackageWithNamespaceV1",
    "GET",
    "/humio/api/v1/repositories/{repository}/files/{namespace}/{package}/{filename}",
    "Download lookup file in namespaced package from NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Name of the view or repository (search domain) that holds the lookup file.\n\nCommon "
        "views for lookup files, with their name in Advanced Event Search in parentheses:\n  search-all (All)  "
        "investigate_view (Falcon)  third-party (Third Party)  falcon_for_it_view (IT Automation)  audit_view (Query "
        "Audit)\n\nThe event_search_all view is deprecated and should not be used, use search-all instead. The views "
        "available depend on the subscriptions and permissions of the API client. Other repositories may also be "
        "available based on customer-specific configuration.",
        "name": "repository",
        "in": "path",
        "required": True
      },
      {
        "type": "string",
        "description": "name of namespace",
        "name": "namespace",
        "in": "path",
        "required": True
      },
      {
        "type": "string",
        "description": "name of package",
        "name": "package",
        "in": "path",
        "required": True
      },
      {
        "type": "string",
        "description": "name of lookup file",
        "name": "filename",
        "in": "path",
        "required": True
      }
    ]
  ],
  [
    "GetLookupFromPackageV1",
    "GET",
    "/humio/api/v1/repositories/{repository}/files/{package}/{filename}",
    "Download lookup file in package from NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Name of the view or repository (search domain) that holds the lookup file.\n\nCommon "
        "views for lookup files, with their name in Advanced Event Search in parentheses:\n  search-all (All)  "
        "investigate_view (Falcon)  third-party (Third Party)  falcon_for_it_view (IT Automation)  audit_view (Query "
        "Audit)\n\nThe event_search_all view is deprecated and should not be used, use search-all instead. The views "
        "available depend on the subscriptions and permissions of the API client. Other repositories may also be "
        "available based on customer-specific configuration.",
        "name": "repository",
        "in": "path",
        "required": True
      },
      {
        "type": "string",
        "description": "name of package",
        "name": "package",
        "in": "path",
        "required": True
      },
      {
        "type": "string",
        "description": "name of lookup file",
        "name": "filename",
        "in": "path",
        "required": True
      }
    ]
  ],
  [
    "StartSearchV1",
    "POST",
    "/humio/api/v1/repositories/{repository}/queryjobs",
    "Initiate search",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Name of the view or repository (search domain) to use.\n\nCommon views, with their "
        "name in Advanced Event Search in parentheses:\n  search-all (All)  investigate_view (Falcon)  third-party "
        "(Third Party)  falcon_for_it_view (IT Automation)\n\nAdditional views:\n  forensics_view (Forensics)  "
        "saas_security_view (SaaS Security)  audit_view (Query Audit)  risks_view (Risks)  aidr_view (AIDR Prompts)  "
        "aidr_metadata_view (AIDR Metadata)  rtr_responses_view (RTR Sensor Responses)  fcs_cloud_logs (FCS Cloud Logs) "
        "  falcon_idp_view (Identity Protection)  ai_gateway_view (AI Gateway)\n\nThe event_search_all view is "
        "deprecated and should not be queried, use search-all instead. Not every value of the #repo field shown in "
        "results can be used here. The views available depend on the subscriptions and permissions of the API client. "
        "Other repositories may also be available based on customer-specific configuration.",
        "name": "repository",
        "in": "path",
        "required": True
      },
      {
        "description": "Query Job JSON request body",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetSearchStatusV1",
    "GET",
    "/humio/api/v1/repositories/{repository}/queryjobs/{id}",
    "Get status of search",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Name of the view or repository (search domain) to use.\n\nCommon views, with their "
        "name in Advanced Event Search in parentheses:\n  search-all (All)  investigate_view (Falcon)  third-party "
        "(Third Party)  falcon_for_it_view (IT Automation)\n\nAdditional views:\n  forensics_view (Forensics)  "
        "saas_security_view (SaaS Security)  audit_view (Query Audit)  risks_view (Risks)  aidr_view (AIDR Prompts)  "
        "aidr_metadata_view (AIDR Metadata)  rtr_responses_view (RTR Sensor Responses)  fcs_cloud_logs (FCS Cloud Logs) "
        "  falcon_idp_view (Identity Protection)  ai_gateway_view (AI Gateway)\n\nThe event_search_all view is "
        "deprecated and should not be queried, use search-all instead. Not every value of the #repo field shown in "
        "results can be used here. The views available depend on the subscriptions and permissions of the API client. "
        "Other repositories may also be available based on customer-specific configuration.",
        "name": "repository",
        "in": "path",
        "required": True
      },
      {
        "type": "string",
        "description": "id of query",
        "name": "id",
        "in": "path",
        "required": True
      }
    ]
  ],
  [
    "StopSearchV1",
    "DELETE",
    "/humio/api/v1/repositories/{repository}/queryjobs/{id}",
    "Stop search",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Name of the view or repository (search domain) to use.\n\nCommon views, with their "
        "name in Advanced Event Search in parentheses:\n  search-all (All)  investigate_view (Falcon)  third-party "
        "(Third Party)  falcon_for_it_view (IT Automation)\n\nAdditional views:\n  forensics_view (Forensics)  "
        "saas_security_view (SaaS Security)  audit_view (Query Audit)  risks_view (Risks)  aidr_view (AIDR Prompts)  "
        "aidr_metadata_view (AIDR Metadata)  rtr_responses_view (RTR Sensor Responses)  fcs_cloud_logs (FCS Cloud Logs) "
        "  falcon_idp_view (Identity Protection)  ai_gateway_view (AI Gateway)\n\nThe event_search_all view is "
        "deprecated and should not be queried, use search-all instead. Not every value of the #repo field shown in "
        "results can be used here. The views available depend on the subscriptions and permissions of the API client. "
        "Other repositories may also be available based on customer-specific configuration.",
        "name": "repository",
        "in": "path",
        "required": True
      },
      {
        "type": "string",
        "description": "id of query",
        "name": "id",
        "in": "path",
        "required": True
      }
    ]
  ],
  [
    "GetParserDependencies",
    "GET",
    "/ngsiem-content/combined/parsers-dependencies/v1",
    "Show which active correlation rules read the fields and tag values of one parser. Use it as a post-change "
    " check: run it after a parser change to find the rules that the change can break. The caller MUST give exactly "
    " one of the query parameters ids and name. An unmatched field means \"not observed in the time window\", not "
    "\"the parser does not emit it\". The analysis can take up to 60 seconds.",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "ID of the parser. Provide ids or name, not both",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Name of the parser, as in the LogScale #type field. Provide ids or name, not both",
        "name": "name",
        "in": "query"
      }
    ]
  ],
  [
    "bulkAddDashboardLabels",
    "POST",
    "/ngsiem-content/entities/bulk-dashboard-labels-add/v1",
    "Add labels to multiple dashboards (max 100 items, non-transactional)",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "bulkRemoveDashboardLabels",
    "POST",
    "/ngsiem-content/entities/bulk-dashboard-labels-remove/v1",
    "Remove labels from multiple dashboards (max 100 items, non-transactional)",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "bulkUpdateDashboardLabels",
    "POST",
    "/ngsiem-content/entities/bulk-dashboard-labels-replace/v1",
    "Replace all labels on multiple dashboards (max 100 items, non-transactional)",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "BulkCreateDashboardsFromTemplate",
    "POST",
    "/ngsiem-content/entities/bulk-dashboards-template/v1",
    "Create Multiple Dashboards from YAML Templates. Processes all items and returns per-item success/failure "
    "results. Failed items are included in the errors array with appropriate HTTP status codes.",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "BulkUpdateDashboardsFromTemplate",
    "PATCH",
    "/ngsiem-content/entities/bulk-dashboards-template/v1",
    "Update Multiple Dashboards from YAML Templates. Processes all items and returns per-item success/failure "
    "results. Failed items are included in the errors array with appropriate HTTP status codes.",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "bulkAddLookupFileLabels",
    "POST",
    "/ngsiem-content/entities/bulk-lookupfile-labels-add/v1",
    "Add labels to multiple lookup files (max 100 items, non-transactional)",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "bulkRemoveLookupFileLabels",
    "POST",
    "/ngsiem-content/entities/bulk-lookupfile-labels-remove/v1",
    "Remove labels from multiple lookup files (max 100 items, non-transactional)",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "bulkUpdateLookupFileLabels",
    "POST",
    "/ngsiem-content/entities/bulk-lookupfile-labels-replace/v1",
    "Replace all labels on multiple lookup files (max 100 items, non-transactional)",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "BulkGetLookupFiles",
    "GET",
    "/ngsiem-content/entities/bulk-lookupfiles/v1",
    "Retrieve Multiple Lookup Files by Filenames in NGSIEM.",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "Lookup file filename(s) (required, multiple allowed)",
        "name": "filename",
        "in": "query",
        "required": True
      },
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "dashboards",
          "parsers-repository",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "BulkCreateLookupFiles",
    "POST",
    "/ngsiem-content/entities/bulk-lookupfiles/v1",
    "Create Multiple Lookup Files. Processes all items and returns per-item success/failure results. Failed "
    "items are included in the errors array with appropriate HTTP status codes.",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "BulkUpdateLookupFiles",
    "PATCH",
    "/ngsiem-content/entities/bulk-lookupfiles/v1",
    "Update Multiple Lookup Files. Processes all items and returns per-item success/failure results. Failed "
    "items are included in the errors array with appropriate HTTP status codes.",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "BulkCreatePersistedAggregations",
    "POST",
    "/ngsiem-content/entities/bulk-persisted-aggregations/v1",
    "Create Multiple Persisted Aggregations. Processes all items and returns per-item success/failure results",
    "ngsiem",
    [
      {
        "description": "bulk create persisted aggregations request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "BulkUpdatePersistedAggregations",
    "PATCH",
    "/ngsiem-content/entities/bulk-persisted-aggregations/v1",
    "Update Multiple Persisted Aggregations. Processes all items and returns per-item success/failure results",
    "ngsiem",
    [
      {
        "description": "bulk update persisted aggregations request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "BulkCreateSavedQueriesFromTemplate",
    "POST",
    "/ngsiem-content/entities/bulk-savedqueries-template/v1",
    "Create Multiple Saved Queries from LogScale YAML Templates. Processes all items and returns per-item "
    "success/failure results. Failed items are included in the errors array with appropriate HTTP status codes.",
    "ngsiem",
    [
      {
        "description": "bulk create saved queries request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "BulkUpdateSavedQueriesFromTemplate",
    "PATCH",
    "/ngsiem-content/entities/bulk-savedqueries-template/v1",
    "Update Multiple Saved Queries from LogScale YAML Templates. Processes all items and returns per-item "
    "success/failure results. Failed items are included in the errors array with appropriate HTTP status codes.",
    "ngsiem",
    [
      {
        "description": "bulk update saved queries request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "bulkAddSavedQueryLabels",
    "POST",
    "/ngsiem-content/entities/bulk-savedquery-labels-add/v1",
    "Add labels to multiple saved queries (max 100 items, non-transactional)",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "bulkRemoveSavedQueryLabels",
    "POST",
    "/ngsiem-content/entities/bulk-savedquery-labels-remove/v1",
    "Remove labels from multiple saved queries (max 100 items, non-transactional)",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "bulkUpdateSavedQueryLabels",
    "POST",
    "/ngsiem-content/entities/bulk-savedquery-labels-replace/v1",
    "Replace all labels on multiple saved queries (max 100 items, non-transactional)",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "updateDashboardLabels",
    "PUT",
    "/ngsiem-content/entities/dashboard-labels/v1",
    "Replace all labels on a single dashboard",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "addDashboardLabels",
    "POST",
    "/ngsiem-content/entities/dashboard-labels/v1",
    "Add multiple labels to a single dashboard",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "removeDashboardLabels",
    "DELETE",
    "/ngsiem-content/entities/dashboard-labels/v1",
    "Remove multiple labels from a single dashboard",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetDashboardTemplate",
    "GET",
    "/ngsiem-content/entities/dashboards-template/v1",
    "Retrieve Dashboard(s) in NGSIEM as LogScale YAML Template. Supports single or multiple IDs.",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "dashboard ID value(s)",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "dashboards",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "CreateDashboardFromTemplate",
    "POST",
    "/ngsiem-content/entities/dashboards-template/v1",
    "Create Dashboard from LogScale YAML Template in NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "formData"
      },
      {
        "type": "string",
        "description": "name of the dashboard",
        "name": "name",
        "in": "formData"
      },
      {
        "type": "file",
        "description": "LogScale dashboard YAML template content, see schema at https://schemas.humio.com/",
        "name": "yaml_template",
        "in": "formData"
      }
    ]
  ],
  [
    "UpdateDashboardFromTemplate",
    "PATCH",
    "/ngsiem-content/entities/dashboards-template/v1",
    "Update Dashboard from LogScale YAML Template in NGSIEM.",
    "ngsiem",
    [
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "formData"
      },
      {
        "type": "string",
        "description": "id of the dashboard",
        "name": "ids",
        "in": "formData"
      },
      {
        "type": "file",
        "description": "LogScale dashboard YAML template content, see schema at https://schemas.humio.com/",
        "name": "yaml_template",
        "in": "formData"
      }
    ]
  ],
  [
    "DeleteDashboard",
    "DELETE",
    "/ngsiem-content/entities/dashboards/v1",
    "Delete Dashboard in NGSIEM",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "dashboard ID value(s). Supports single or multiple IDs for bulk delete.",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "updateFileLabels",
    "PUT",
    "/ngsiem-content/entities/lookupfile-labels/v1",
    "Replace all labels on a single file",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "addFileLabels",
    "POST",
    "/ngsiem-content/entities/lookupfile-labels/v1",
    "Add multiple labels to a single file",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "removeFileLabels",
    "DELETE",
    "/ngsiem-content/entities/lookupfile-labels/v1",
    "Remove multiple labels from a single file",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "UpdateLookupFileEntries",
    "PATCH",
    "/ngsiem-content/entities/lookupfiles-entries/v1",
    "Update entries in an existing Lookup File in NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "parsers-repository",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "formData"
      },
      {
        "type": "string",
        "description": "Filename of the lookup file to update",
        "name": "filename",
        "in": "formData"
      },
      {
        "type": "file",
        "description": "The file content for updating or appending the entries",
        "name": "file",
        "in": "formData"
      },
      {
        "type": "string",
        "enum": [
          "append",
          "update"
        ],
        "description": "How to update the file entries",
        "name": "update_mode",
        "in": "formData"
      },
      {
        "type": "string",
        "description": "For update mode, the comma separated list of key columns to use when matching entries "
        "(REQUIRED when update_mode=update)",
        "name": "key_columns",
        "in": "formData"
      },
      {
        "type": "string",
        "enum": [
          "true",
          "false"
        ],
        "description": "For update mode, whether to ignore case when matching keys (REQUIRED when update_mode=update)",
        "name": "ignore_case",
        "in": "formData"
      }
    ]
  ],
  [
    "GetLookupFile",
    "GET",
    "/ngsiem-content/entities/lookupfiles/v1",
    "Retrieve Lookup File in NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "lookup file filename",
        "name": "filename",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "dashboards",
          "parsers-repository",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "CreateLookupFile",
    "POST",
    "/ngsiem-content/entities/lookupfiles/v1",
    "Create Lookup File in NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "falcon-for-it",
          "third-party",
          "parsers-repository"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "formData"
      },
      {
        "type": "string",
        "description": "Filename of the lookup file to create",
        "name": "filename",
        "in": "formData"
      },
      {
        "type": "file",
        "description": "file content to upload",
        "name": "file",
        "in": "formData"
      }
    ]
  ],
  [
    "DeleteLookupFile",
    "DELETE",
    "/ngsiem-content/entities/lookupfiles/v1",
    "Delete Lookup File in NGSIEM",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "lookup file filename(s). Supports single or multiple filenames for bulk delete.",
        "name": "filename",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "parsers-repository",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "UpdateLookupFile",
    "PATCH",
    "/ngsiem-content/entities/lookupfiles/v1",
    "Update an entire Lookup File in NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "falcon-for-it",
          "third-party",
          "parsers-repository",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "formData"
      },
      {
        "type": "string",
        "description": "Filename of the lookup file to update",
        "name": "filename",
        "in": "formData"
      },
      {
        "type": "file",
        "description": "file content to upload",
        "name": "file",
        "in": "formData"
      }
    ]
  ],
  [
    "CloneParser",
    "POST",
    "/ngsiem-content/entities/parsers-clone/v1",
    "Clone an existing parser with a new name",
    "ngsiem",
    [
      {
        "description": "clone parser request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "CreateParserExtension",
    "POST",
    "/ngsiem-content/entities/parsers-extensions/v1",
    "Create a Parser extension in NGSIEM for the provided base parser.",
    "ngsiem",
    [
      {
        "description": "create parser extension request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "UpdateParserExtension",
    "PATCH",
    "/ngsiem-content/entities/parsers-extensions/v1",
    "Update an existing Parser extension in NGSIEM. At least one field must be provided for update.",
    "ngsiem",
    [
      {
        "description": "update parser extension request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetParserRollbackOptions",
    "GET",
    "/ngsiem-content/entities/parsers-rollback/v1",
    "Retrieve available rollback versions for a parser. Returns a list of previous versions that the parser "
    "can be rolled back to, including version metadata, changelog, and author information.",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "The unique identifier for the parser",
        "name": "parser_id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "RollbackParser",
    "POST",
    "/ngsiem-content/entities/parsers-rollback/v1",
    "Rollback a parser to a previously installed version. This operation changes the active parser version to "
    "a specified earlier version. The rollback is recorded in audit logs with the initiator's identity. Requires "
    "parser_id and target_version in the request body.",
    "ngsiem",
    [
      {
        "description": "rollback parser request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "TestParserFromTemplate",
    "POST",
    "/ngsiem-content/entities/parsers-template-test/v1",
    "Test Parser from LogScale YAML Template in NGSIEM",
    "ngsiem",
    [
      {
        "type": "file",
        "description": "LogScale Parser YAML template content, see schema at https://schemas.humio.com/",
        "name": "yaml_template",
        "in": "formData"
      },
      {
        "type": "boolean",
        "description": "When true, schema validation is enforced (CPS) and validates against Crowdstrike "
        "Parsing Standard\n\n",
        "name": "schema_validation_enabled",
        "in": "formData"
      }
    ]
  ],
  [
    "GetParserTemplate",
    "GET",
    "/ngsiem-content/entities/parsers-template/v1",
    "Retrieve Parser in NGSIEM as LogScale YAML Template",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "parser ID value",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "parsers-repository"
        ],
        "description": "name of repository",
        "name": "repository",
        "in": "query"
      }
    ]
  ],
  [
    "CreateParserFromTemplate",
    "POST",
    "/ngsiem-content/entities/parsers-template/v1",
    "Create Parser from LogScale YAML Template in NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "enum": [
          "parsers-repository"
        ],
        "description": "name of repository",
        "name": "repository",
        "in": "formData"
      },
      {
        "type": "file",
        "description": "LogScale Parser YAML template content, see schema at https://schemas.humio.com/",
        "name": "yaml_template",
        "in": "formData"
      }
    ]
  ],
  [
    "UpdateParserFromTemplate",
    "PATCH",
    "/ngsiem-content/entities/parsers-template/v1",
    "Update Parser in NGSIEM from YAML Template. Please note that name changes are not supported, but rather "
    "should be created as a new parser.",
    "ngsiem",
    [
      {
        "type": "string",
        "enum": [
          "parsers-repository"
        ],
        "description": "name of repository",
        "name": "repository",
        "in": "formData"
      },
      {
        "type": "string",
        "description": "id of the parser",
        "name": "ids",
        "in": "formData"
      },
      {
        "type": "file",
        "description": "LogScale Parser YAML template content, see schema at https://schemas.humio.com/",
        "name": "yaml_template",
        "in": "formData"
      }
    ]
  ],
  [
    "UpdateParserAutoUpdatePolicy",
    "PUT",
    "/ngsiem-content/entities/parsers/autoupdate/v1",
    "Updates a parser auto update policy - 'on' enables auto-updates, 'off' disables them",
    "ngsiem",
    [
      {
        "description": "update parser auto update policy request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "BulkInstallParsers",
    "POST",
    "/ngsiem-content/entities/parsers/bulk-install/v1",
    "Installs multiple CrowdStrike-managed out-of-the-box (OOTB) parsers into the customer's repository in a "
    "single operation. This endpoint provisions multiple pre-built parsers with their specific versions for the "
    "requesting customer ID (CID). The parsers are installed as-is and cannot be modified by the customer. Requires "
    "an array of parsers with parser_id and version in the request body. Maximum 100 parsers per request.",
    "ngsiem",
    [
      {
        "description": "bulk install parsers request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "InstallParser",
    "POST",
    "/ngsiem-content/entities/parsers/install/v1",
    "Installs a CrowdStrike-managed out-of-the-box (OOTB) parser into the customer's repository. This endpoint "
    " provisions a pre-built parser with a specific version for the requesting customer ID (CID). The parser is "
    "installed as-is and cannot be modified by the customer. Requires parser_id and version in the request body.",
    "ngsiem",
    [
      {
        "description": "create parser install request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetParser",
    "GET",
    "/ngsiem-content/entities/parsers/v1",
    "Retrieve Parser in NGSIEM. This endpoint has been deprecated in favour of the GetParserTemplate API.",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "parser ID value",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "parsers-repository"
        ],
        "description": "name of repository",
        "name": "repository",
        "in": "query"
      }
    ]
  ],
  [
    "CreateParser",
    "POST",
    "/ngsiem-content/entities/parsers/v1",
    "Create Parser in NGSIEM. This endpoint has been deprecated in favour of the CreateParserFromTemplate API.",
    "ngsiem",
    [
      {
        "description": "create parser request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeleteParser",
    "DELETE",
    "/ngsiem-content/entities/parsers/v1",
    "Delete Parser in NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "parser ID value",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "parsers-repository"
        ],
        "description": "name of repository",
        "name": "repository",
        "in": "query"
      }
    ]
  ],
  [
    "UpdateParser",
    "PATCH",
    "/ngsiem-content/entities/parsers/v1",
    "Update Parser in NGSIEM. Please note that name changes are not supported, but rather should be created as "
    "a new parser.  This endpoint has been deprecated in favour of the UpdateParserFromTemplate API.",
    "ngsiem",
    [
      {
        "description": "update parser request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetPersistedAggregation",
    "GET",
    "/ngsiem-content/entities/persisted-aggregations/v1",
    "Get a persisted aggregation by ID",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Persisted aggregation ID",
        "name": "ids",
        "in": "query",
        "required": True
      },
      {
        "type": "string",
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "CreatePersistedAggregation",
    "POST",
    "/ngsiem-content/entities/persisted-aggregations/v1",
    "Create a Persisted Aggregation in LogScale",
    "ngsiem",
    [
      {
        "description": "create persisted aggregation request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeletePersistedAggregation",
    "DELETE",
    "/ngsiem-content/entities/persisted-aggregations/v1",
    "Delete one or more Persisted Aggregations by ID",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "Persisted aggregation ID(s) to delete. Supports single or multiple IDs.",
        "name": "ids",
        "in": "query",
        "required": True
      },
      {
        "type": "string",
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "UpdatePersistedAggregation",
    "PATCH",
    "/ngsiem-content/entities/persisted-aggregations/v1",
    "Update a Persisted Aggregation. Supports renaming via currentName → newName",
    "ngsiem",
    [
      {
        "description": "update persisted aggregation request",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetSavedQueryTemplate",
    "GET",
    "/ngsiem-content/entities/savedqueries-template/v1",
    "Retrieve Saved Quer(ies) in NGSIEM as LogScale YAML Template. Supports single or multiple IDs.",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "saved query ID value(s)",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "dashboards",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "CreateSavedQuery",
    "POST",
    "/ngsiem-content/entities/savedqueries-template/v1",
    "Create Saved Query from LogScale YAML Template in NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "formData"
      },
      {
        "type": "file",
        "description": "LogScale Saved Query YAML template content, see schema at https://schemas.humio.com/",
        "name": "yaml_template",
        "in": "formData"
      }
    ]
  ],
  [
    "UpdateSavedQueryFromTemplate",
    "PATCH",
    "/ngsiem-content/entities/savedqueries-template/v1",
    "Update Saved Query from LogScale YAML Template in NGSIEM.",
    "ngsiem",
    [
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "formData"
      },
      {
        "type": "string",
        "description": "id of the saved query",
        "name": "ids",
        "in": "formData"
      },
      {
        "type": "file",
        "description": "LogScale Saved Query YAML template content, see schema at https://schemas.humio.com/",
        "name": "yaml_template",
        "in": "formData"
      }
    ]
  ],
  [
    "DeleteSavedQuery",
    "DELETE",
    "/ngsiem-content/entities/savedqueries/v1",
    "Delete Saved Query in NGSIEM",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "saved query ID value(s). Supports single or multiple IDs for bulk delete.",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "updateSavedQueryLabels",
    "PUT",
    "/ngsiem-content/entities/savedquery-labels/v1",
    "Replace all labels on a single saved query",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "addSavedQueryLabels",
    "POST",
    "/ngsiem-content/entities/savedquery-labels/v1",
    "Add multiple labels to a saved query",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "removeSavedQueryLabels",
    "DELETE",
    "/ngsiem-content/entities/savedquery-labels/v1",
    "Remove multiple labels from a saved query",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetScheduledReport",
    "GET",
    "/ngsiem-content/entities/scheduled-reports/v1",
    "Get Scheduled Report(s) in LogScale",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "scheduled report ID value(s)",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "CreateScheduledReport",
    "POST",
    "/ngsiem-content/entities/scheduled-reports/v1",
    "Create a Scheduled Report in LogScale",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeleteScheduledReport",
    "DELETE",
    "/ngsiem-content/entities/scheduled-reports/v1",
    "Delete Scheduled Report(s) in LogScale",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "scheduled report ID value(s). Supports single or multiple IDs for bulk delete.",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "UpdateScheduledReport",
    "PATCH",
    "/ngsiem-content/entities/scheduled-reports/v1",
    "Update a Scheduled Report in LogScale",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "ListDashboards",
    "GET",
    "/ngsiem-content/queries/dashboards/v1",
    "List Dashboards in NGSIEM with Pagination and Filtering. Returns dashboard ID and name. Supports "
    "pagination (default limit: 50) and optional name filtering.",
    "ngsiem",
    [
      {
        "type": "string",
        "default": "50",
        "pattern": "^\\d{1,4}$",
        "description": "maximum number of results to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "0",
        "pattern": "^\\d{1,4}$",
        "description": "number of results to offset the returned results by",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter to apply to the name of the content, only currently support text match on "
        "name field: name:~'value'",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "dashboards",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "ListLookupFiles",
    "GET",
    "/ngsiem-content/queries/lookupfiles/v1",
    "List Lookup Files in NGSIEM with Pagination and Filtering. Supports bulk listing with pagination (default "
    "limit: 50) and optional name filtering.",
    "ngsiem",
    [
      {
        "type": "string",
        "default": "50",
        "pattern": "^\\d{1,4}$",
        "description": "maximum number of results to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "0",
        "pattern": "^\\d{1,4}$",
        "description": "number of results to offset the returned results by",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter to apply to the name of the content, only currently support text match on "
        "name field: name:~'value'",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "dashboards",
          "parsers-repository",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "ListParsers",
    "GET",
    "/ngsiem-content/queries/parsers/v1",
    "List Parsers in NGSIEM",
    "ngsiem",
    [
      {
        "type": "string",
        "default": "50",
        "pattern": "^\\d{1,4}$",
        "description": "maximum number of results to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "0",
        "pattern": "^\\d{1,4}$",
        "description": "number of results to offset the returned results by",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter to apply to the name of the content, only currently support text match on "
        "name field: name:~'value'",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "parsers-repository"
        ],
        "description": "name of repository",
        "name": "repository",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "true",
          "false"
        ],
        "description": "filter parsers by update availability",
        "name": "update_available",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "ootb",
          "custom",
          "extension"
        ],
        "description": "filter parsers by type",
        "name": "parser_type",
        "in": "query"
      }
    ]
  ],
  [
    "ListPersistedAggregations",
    "GET",
    "/ngsiem-content/queries/persisted-aggregations/v1",
    "List persisted aggregations in a search domain with pagination",
    "ngsiem",
    [
      {
        "type": "string",
        "default": "50",
        "pattern": "^\\d{1,4}$",
        "description": "maximum number of results to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "0",
        "pattern": "^\\d{1,4}$",
        "description": "number of results to offset the returned results by",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter to apply to the name of the content, only currently support text match on "
        "name field: name:~'value'",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "ListSavedQueries",
    "GET",
    "/ngsiem-content/queries/savedqueries/v1",
    "List Saved Queries in NGSIEM with Pagination and Filtering. Supports bulk listing with pagination "
    "(default limit: 50) and optional name filtering.",
    "ngsiem",
    [
      {
        "type": "string",
        "default": "50",
        "pattern": "^\\d{1,4}$",
        "description": "maximum number of results to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "0",
        "pattern": "^\\d{1,4}$",
        "description": "number of results to offset the returned results by",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter to apply to the name of the content, only currently support text match on "
        "name field: name:~'value'",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "all",
          "falcon",
          "third-party",
          "dashboards",
          "query-audit"
        ],
        "description": "name of search domain (view or repo)",
        "name": "search_domain",
        "in": "query"
      }
    ]
  ],
  [
    "ListScheduledReports",
    "GET",
    "/ngsiem-content/queries/scheduled-reports/v1",
    "List Scheduled Reports in a view with Pagination and Filtering. Returns scheduled report details. "
    "Supports pagination (default limit: 50) and optional name filtering.",
    "ngsiem",
    [
      {
        "type": "string",
        "default": "50",
        "pattern": "^\\d{1,4}$",
        "description": "maximum number of results to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "0",
        "pattern": "^\\d{1,4}$",
        "description": "number of results to offset the returned results by",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter to apply to the name of the content, only currently support text match on "
        "name field: name:~'value'",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "name of view or repo",
        "name": "view_name",
        "in": "query"
      }
    ]
  ],
  [
    "ListFleetConfigurations",
    "GET",
    "/ngsiem-fleet-management/combined/configurations/v1",
    "List fleet configurations with offset/limit pagination",
    "ngsiem",
    [
      {
        "type": "string",
        "default": "50",
        "pattern": "^\\d{1,4}$",
        "description": "maximum number of results to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "0",
        "pattern": "^\\d{1,4}$",
        "description": "number of results to offset the returned results by",
        "name": "offset",
        "in": "query"
      }
    ]
  ],
  [
    "ListEnrollmentTokens",
    "GET",
    "/ngsiem-fleet-management/combined/enrollment-tokens/v1",
    "List enrollment tokens with offset/limit pagination",
    "ngsiem",
    [
      {
        "type": "string",
        "default": "50",
        "pattern": "^\\d{1,4}$",
        "description": "maximum number of results to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "0",
        "pattern": "^\\d{1,4}$",
        "description": "number of results to offset the returned results by",
        "name": "offset",
        "in": "query"
      }
    ]
  ],
  [
    "GetFleetConfigurationEntities",
    "GET",
    "/ngsiem-fleet-management/entities/configurations/v1",
    "Get fleet configuration(s) by ID",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "fleet configuration ID value(s). Supports single or multiple IDs, up to 100 per request.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetEnrollmentTokenEntities",
    "GET",
    "/ngsiem-fleet-management/entities/enrollment-tokens/v1",
    "Get enrollment token(s) by ID (entities endpoint)",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "enrollment token ID value(s).",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "CreateEnrollmentToken",
    "POST",
    "/ngsiem-fleet-management/entities/enrollment-tokens/v1",
    "Create enrollment token",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeleteEnrollmentTokens",
    "DELETE",
    "/ngsiem-fleet-management/entities/enrollment-tokens/v1",
    "Delete one or more enrollment tokens by ID",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "enrollment token ID value(s) to delete. Supports single or multiple IDs for bulk "
        "delete, up to 100 per request.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "UpdateEnrollmentTokens",
    "PATCH",
    "/ngsiem-fleet-management/entities/enrollment-tokens/v1",
    "Update the configuration assignment of one or more enrollment tokens by ID",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "enrollment token ID value(s) to update. Supports single or multiple IDs, up to 100 per "
        "request; every ID receives the same configuration assignment.",
        "name": "ids",
        "in": "query",
        "required": True
      },
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetFleetConfigurationIDs",
    "GET",
    "/ngsiem-fleet-management/queries/configurations/v1",
    "Get fleet configuration IDs only (queries endpoint for pagination)",
    "ngsiem",
    [
      {
        "type": "string",
        "default": "50",
        "pattern": "^\\d{1,4}$",
        "description": "maximum number of results to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "0",
        "pattern": "^\\d{1,4}$",
        "description": "number of results to offset the returned results by",
        "name": "offset",
        "in": "query"
      }
    ]
  ],
  [
    "GetEnrollmentTokenIDs",
    "GET",
    "/ngsiem-fleet-management/queries/enrollment-tokens/v1",
    "Get enrollment token IDs only (queries endpoint for pagination)",
    "ngsiem",
    [
      {
        "type": "string",
        "default": "50",
        "pattern": "^\\d{1,4}$",
        "description": "maximum number of results to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "0",
        "pattern": "^\\d{1,4}$",
        "description": "number of results to offset the returned results by",
        "name": "offset",
        "in": "query"
      }
    ]
  ],
  [
    "ExternalListDataConnections",
    "GET",
    "/ngsiem/combined/connections/v1",
    "List and search data connections",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Optional filter criteria in FQL format",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "Starting position for pagination",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "Maximum number of items to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Sort field and direction",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "ExternalListDataConnectors",
    "GET",
    "/ngsiem/combined/connectors/v1",
    "List available data connectors",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Optional filter criteria in FQL format",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "Starting position for pagination",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "Maximum number of items to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Sort field and direction",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "ExternalGetDataConnectionStatus",
    "GET",
    "/ngsiem/entities/connections/status/v1",
    "Get data connection provisioning status",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Unique identifier of the data connection",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "ExternalUpdateDataConnectionStatus",
    "PATCH",
    "/ngsiem/entities/connections/status/v1",
    "Update data connection status",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Unique identifier of the data connection",
        "name": "ids",
        "in": "query",
        "required": True
      },
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "ExternalGetDataConnectionToken",
    "GET",
    "/ngsiem/entities/connections/token/v1",
    "Get Ingest token for data connection",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Unique identifier of the data connection",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "ExternalRegenerateDataConnectionToken",
    "POST",
    "/ngsiem/entities/connections/token/v1",
    "Regenerate Ingest token for data connection",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Unique identifier of the data connection",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "ExternalGetDataConnectionByID",
    "GET",
    "/ngsiem/entities/connections/v1",
    "Get data connection by ID",
    "ngsiem",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Unique identifier of the data connection",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "ExternalCreateDataConnection",
    "POST",
    "/ngsiem/entities/connections/v1",
    "Create a new data connection",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "ExternalDeleteDataConnection",
    "DELETE",
    "/ngsiem/entities/connections/v1",
    "Delete a data connection",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Unique identifier of the data connection",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "ExternalUpdateDataConnection",
    "PATCH",
    "/ngsiem/entities/connections/v1",
    "Update a data connection",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Unique identifier of the data connection",
        "name": "ids",
        "in": "query",
        "required": True
      },
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "ExternalListConnectorConfigs",
    "GET",
    "/ngsiem/entities/connectors/configs/v1",
    "List configurations for a data connector",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Unique identifier of the data connector",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "ExternalCreateConnectorConfig",
    "POST",
    "/ngsiem/entities/connectors/configs/v1",
    "Create a new configuration for a data connector",
    "ngsiem",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "ExternalDeleteConnectorConfigs",
    "DELETE",
    "/ngsiem/entities/connectors/configs/v1",
    "Delete data connection config",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Unique identifier of the connector",
        "name": "connector_id",
        "in": "query",
        "required": True
      },
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "maxItems": 20,
        "description": "Unique identifiers of the config(s) to delete",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "ExternalPatchConnectorConfig",
    "PATCH",
    "/ngsiem/entities/connectors/configs/v1",
    "Patch configurations for a data connector",
    "ngsiem",
    [
      {
        "type": "string",
        "description": "Unique id of the config to update",
        "name": "ids",
        "in": "query",
        "required": True
      },
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ]
]
