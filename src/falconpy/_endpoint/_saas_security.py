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

_saas_security_endpoints = [
  [
    "GetMetricsV3",
    "GET",
    "/saas-security/aggregates/check-metrics/v3",
    "GET Metrics",
    "saas_security",
    [
      {
        "type": "string",
        "enum": [
          "Can't Run",
          "Dismissed",
          "Failed",
          "Passed",
          "Pending",
          "Stale",
          "NA",
          "Not Available"
        ],
        "description": "Exposure status",
        "name": "status",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of integration IDs",
        "name": "integration_id",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          1,
          2,
          3
        ],
        "description": "Impact",
        "name": "impact",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Compliance",
        "name": "compliance",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "apps",
          "devices",
          "users",
          "assets",
          "permissions",
          "shadow_vendors",
          "Falcon Shield Security Check",
          "custom"
        ],
        "description": "Check Type",
        "name": "check_type",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of check tags names or ids",
        "name": "check_tags",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Business owner email of the integration the check belongs to",
        "name": "business_owner",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Org domain of the integration the check belongs to",
        "name": "org_domain",
        "in": "query"
      }
    ]
  ],
  [
    "GetAiAgentDetails",
    "GET",
    "/saas-security/entities/ai-agent-details/v3",
    "GET AI Agent Details",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Agent item ID in format: 'agent_id|||integration_id' (id)",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetAiAgentsInventory",
    "GET",
    "/saas-security/entities/ai-agents/v3",
    "GET AI Agents Inventory",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Agent name (partial match)",
        "name": "name",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of integration IDs",
        "name": "integration_id",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Filter by access value (exact match)",
        "name": "access",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Filter by agent owner email (partial match)",
        "name": "agent_owner",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Filter by a single tool type contained in the agent's tool types",
        "name": "tool_type",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Filter by a single knowledge source contained in the agent's knowledge sources",
        "name": "knowledge_source",
        "in": "query"
      }
    ]
  ],
  [
    "GetAlertsV3",
    "GET",
    "/saas-security/entities/alerts/v3",
    "GET Alert by ID or GET Alerts",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Alert ID",
        "name": "id",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "The last id of the alert you want to get",
        "name": "last_id",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "configuration_drift",
          "check_degraded",
          "integration_failure",
          "threat"
        ],
        "description": "The type of alert you want to get",
        "name": "type",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of integration ID's of the alert you want to get",
        "name": "integration_id",
        "in": "query"
      },
      {
        "type": "string",
        "format": "date-time",
        "description": "The start date of the alert you want to get (in YYYY-MM-DD format)",
        "name": "from_date",
        "in": "query"
      },
      {
        "type": "string",
        "format": "date-time",
        "description": "The end date of the alert you want to get (in YYYY-MM-DD format)",
        "name": "to_date",
        "in": "query"
      },
      {
        "type": "boolean",
        "name": "ascending",
        "in": "query"
      }
    ]
  ],
  [
    "GetAppJournalV3",
    "GET",
    "/saas-security/entities/app-journal/v3",
    "GET App Journal",
    "saas_security",
    [
      {
        "type": "string",
        "description": "App item identity (app_item_id, format 'app_id|||integration_id')",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Filter by entry author: a full or partial creator name, a creator email address, or an API client id",
        "name": "author",
        "in": "query"
      }
    ]
  ],
  [
    "CreateAppJournalCommentV3",
    "POST",
    "/saas-security/entities/app-journal/v3",
    "POST App Journal Comment",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetAppInventoryUsers",
    "GET",
    "/saas-security/entities/app-users/v3",
    "GET Application Users",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Item ID in format: 'integration_id|||app_id' (item_id)",
        "name": "item_id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetAppInventory",
    "GET",
    "/saas-security/entities/apps/v3",
    "GET Applications Inventory",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Comma separated list of app types",
        "name": "type",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "approved",
          "in review",
          "rejected",
          "unclassified"
        ],
        "description": "Comma separated list of application statuses (approved, in review, rejected, unclassified)",
        "name": "status",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of access levels",
        "name": "access_level",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of scopes",
        "name": "scopes",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Users. Format: 'is equal value' or 'contains value' or 'value' (implies 'is equal value')",
        "name": "users",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of groups",
        "name": "groups",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Last activity was within or was not within the last 'value' days. Format: 'was value' "
        "or 'was not value' or 'value' (implies 'was value'). 'value' is an integer",
        "name": "last_activity",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of integration IDs",
        "name": "integration_id",
        "in": "query"
      }
    ]
  ],
  [
    "GetSecurityCheckAffectedV3",
    "GET",
    "/saas-security/entities/check-affected/v3",
    "GET Security Check Affected",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      }
    ]
  ],
  [
    "DismissAffectedEntityV3",
    "POST",
    "/saas-security/entities/check-dismiss-affected/v3",
    "POST Dismiss Affected Entity",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      },
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "DismissSecurityCheckV3",
    "POST",
    "/saas-security/entities/check-dismiss/v3",
    "POST Dismiss Security Check by ID",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      },
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "SetCheckImpactV3",
    "POST",
    "/saas-security/entities/check-impact/v3",
    "POST Set a Security Check Impact",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      },
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetCheckJournalV3",
    "GET",
    "/saas-security/entities/check-journal/v3",
    "GET Security Check Journal",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Filter by entry author: a full or partial creator name, a creator email address, or an API client id",
        "name": "author",
        "in": "query"
      }
    ]
  ],
  [
    "CreateCheckJournalCommentV3",
    "POST",
    "/saas-security/entities/check-journal/v3",
    "POST Security Check Journal Comment",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetCheckParamsV3",
    "GET",
    "/saas-security/entities/check-params/v3",
    "GET List Security Check Params",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "SetCheckParamV3",
    "POST",
    "/saas-security/entities/check-params/v3",
    "POST Set a Security Check Param",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      },
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "RestoreAffectedEntityV3",
    "POST",
    "/saas-security/entities/check-restore-affected/v3",
    "POST Restore Affected Entity",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      },
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "RestoreSecurityCheckV3",
    "POST",
    "/saas-security/entities/check-restore/v3",
    "POST Restore Security Check by ID",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      },
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetCheckTagsV3",
    "GET",
    "/saas-security/entities/check-tags/v3",
    "GET List Check Tags",
    "saas_security",
    []
  ],
  [
    "ConnectCheckTagV3",
    "POST",
    "/saas-security/entities/check-tags/v3",
    "POST Connect a Check Tag to a Security Check",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "type": "string",
        "description": "Check Tag ID",
        "name": "tag_id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "DisconnectCheckTagV3",
    "DELETE",
    "/saas-security/entities/check-tags/v3",
    "DELETE Disconnect a Check Tag from a Security Check",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "type": "string",
        "description": "Check Tag ID",
        "name": "tag_id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetSecurityCheckChangeLogV3",
    "GET",
    "/saas-security/entities/checks-change-log/v3",
    "GET Security Check Change Log",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Actions to filter by, comma separated (e.g. renamed,impact_changed)",
        "name": "action",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Supported integration (app) ids to filter by, comma separated",
        "name": "app",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Security check id - stable across a rename, so it returns the whole history",
        "name": "check_id",
        "in": "query"
      },
      {
        "type": "string",
        "format": "date-time",
        "description": "From Date (in YYYY-MM-DD format)",
        "name": "from_date",
        "in": "query"
      },
      {
        "type": "string",
        "format": "date-time",
        "description": "To Date (in YYYY-MM-DD format)",
        "name": "to_date",
        "in": "query"
      }
    ]
  ],
  [
    "GetSecurityChecksV3",
    "GET",
    "/saas-security/entities/checks/v3",
    "GET Security Check by ID or GET List Security Checks",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "Can't Run",
          "Dismissed",
          "Failed",
          "Passed",
          "Pending",
          "Stale",
          "NA",
          "Not Available"
        ],
        "description": "Exposure status",
        "name": "status",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of integration IDs",
        "name": "integration_id",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "Low",
          "Medium",
          "High"
        ],
        "description": "Impact",
        "name": "impact",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Compliance",
        "name": "compliance",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "apps",
          "devices",
          "users",
          "assets",
          "permissions",
          "shadow_vendors",
          "Falcon Shield Security Check",
          "custom"
        ],
        "description": "Check Type",
        "name": "check_type",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of check tags names or ids",
        "name": "check_tags",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Business owner email of the integration the check belongs to",
        "name": "business_owner",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Org domain of the integration the check belongs to",
        "name": "org_domain",
        "in": "query"
      }
    ]
  ],
  [
    "GetSecurityCheckComplianceV3",
    "GET",
    "/saas-security/entities/compliance/v3",
    "GET Compliance",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Security Check ID",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "IntegrationBuilderEndTransactionV3",
    "POST",
    "/saas-security/entities/custom-integration-close/v3",
    "POST Data Upload Transaction Completion",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Integration ID",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "IntegrationBuilderResetV3",
    "POST",
    "/saas-security/entities/custom-integration-reset/v3",
    "Reset",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Integration ID",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "IntegrationBuilderGetStatusV3",
    "GET",
    "/saas-security/entities/custom-integration-status/v3",
    "GET Status",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Integration ID",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "IntegrationBuilderUploadV3",
    "POST",
    "/saas-security/entities/custom-integration-upload/v3",
    "POST Upload",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      },
      {
        "type": "string",
        "description": "Integration ID",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "type": "string",
        "description": "Source ID",
        "name": "source_id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetAssetInventoryV3",
    "GET",
    "/saas-security/entities/data/v3",
    "GET Data Inventory",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Comma separated list of integration IDs",
        "name": "integration_id",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of resource types",
        "name": "resource_type",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of access levels",
        "name": "access_level",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Last accessed date was within or was not within the last 'value' days. Format: 'was "
        "value' or 'was not value' or 'value' (implies 'was value'). 'value' is an integer",
        "name": "last_accessed",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Last modified date was within or was not within the last 'value' days. Format: 'was "
        "value' or 'was not value' or 'value' (implies 'was value'). 'value' is an integer",
        "name": "last_modified",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Resource name contains 'value' (case insensitive)",
        "name": "resource_name",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Password protected",
        "name": "password_protected",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Resource owner contains 'value' (case insensitive)",
        "name": "resource_owner",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Resource owner enabled",
        "name": "resource_owner_enabled",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of unmanaged domains",
        "name": "unmanaged_domain",
        "in": "query"
      }
    ]
  ],
  [
    "GetDeviceInventoryV3",
    "GET",
    "/saas-security/entities/devices/v3",
    "GET Device Inventory",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Comma separated integration ID's",
        "name": "integration_id",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Email",
        "name": "email",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Privileged Only",
        "name": "privileged_only",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Unassociated Devices",
        "name": "unassociated_devices",
        "in": "query"
      }
    ]
  ],
  [
    "GetDiscoveredInstances",
    "GET",
    "/saas-security/entities/discovered-instances/v3",
    "GET Discovered Vendor Instances",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Vendor primary domain (exact match), e.g. salesforce.com",
        "name": "primary_domain",
        "in": "query",
        "required": True
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Instance name contains 'value' (case insensitive). Only matching instances are "
        "returned, and domains without any are omitted",
        "name": "name",
        "in": "query"
      }
    ]
  ],
  [
    "GetDiscoveredVendorDevices",
    "GET",
    "/saas-security/entities/discovered-vendor-devices/v3",
    "GET Discovered Vendor Devices",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Vendor primary domain (exact match), e.g. salesforce.com",
        "name": "primary_domain",
        "in": "query",
        "required": True
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "One of the vendor's domains (exact match), e.g. force.com. Defaults to all of them",
        "name": "domain",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of instance names (exact match), under domain when given, "
        "otherwise under any of the vendor's domains",
        "name": "instances",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Department of the device's user (exact match)",
        "name": "department",
        "in": "query"
      }
    ]
  ],
  [
    "GetDiscoveredVendorJournalV3",
    "GET",
    "/saas-security/entities/discovered-vendor-journal/v3",
    "GET Discovered Vendor Journal",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Discovered vendor primary domain, e.g. salesforce.com",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Filter by entry author: a full or partial creator name, a creator email address, or an API client id",
        "name": "author",
        "in": "query"
      }
    ]
  ],
  [
    "CreateDiscoveredVendorJournalCommentV3",
    "POST",
    "/saas-security/entities/discovered-vendor-journal/v3",
    "POST Discovered Vendor Journal Comment",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetDiscoveredVendors",
    "GET",
    "/saas-security/entities/discovered-vendors/v3",
    "GET Discovered Vendors",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Vendor primary domain (exact match), e.g. salesforce.com",
        "name": "primary_domain",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Vendor name contains 'value' (case insensitive)",
        "name": "vendor_name",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "high",
          "medium",
          "low",
          "none"
        ],
        "description": "Vendor relevance. Filters on the last consolidated relevance, so a relevance modified "
        "just now may take effect in the filter only after the next inventory refresh",
        "name": "relevance",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of categories (exact match), matching vendors having any of them",
        "name": "category",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Include the departments of the vendor's users in the response",
        "name": "include_departments",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Department (exact match) of the vendor's users",
        "name": "department",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Whether login activity to the vendor was observed",
        "name": "login_indicator",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Whether the vendor has OAuth apps",
        "name": "has_oauth_apps",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Whether the vendor has sign-in apps",
        "name": "has_signin_apps",
        "in": "query"
      },
      {
        "type": "string",
        "format": "date-time",
        "description": "ISO 8601 datetime. Returns vendors last seen at or after it. Last seen is recorded per day",
        "name": "last_seen",
        "in": "query"
      }
    ]
  ],
  [
    "UpdateDiscoveredVendorRelevance",
    "PATCH",
    "/saas-security/entities/discovered-vendors/v3",
    "PATCH Update Discovered Vendor Relevance",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetIntegrationsV3",
    "GET",
    "/saas-security/entities/integrations/v3",
    "GET Integrations",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Comma separated SaaS ID's",
        "name": "saas_id",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated integration ID's. Also matches the parent of a multi-instance "
        "integration (as returned by POST create), which the unfiltered list does not show",
        "name": "integration_id",
        "in": "query"
      },
      {
        "type": "string",
        "description": "SaaS names. Comma separated or repeated param, case insensitive, matches any",
        "name": "saas_name",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Integration aliases. Comma separated or repeated param, case insensitive, matches any",
        "name": "alias",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Business owner names or emails. Comma separated or repeated param, case insensitive, matches any",
        "name": "business_owners",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Organization domains. Comma separated or repeated param, case insensitive, matches "
        "any. organization_domain is an alias",
        "name": "org_domain",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Integration status: succeeded, partial, failed. Comma separated",
        "name": "status",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Enabled",
        "name": "enabled",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "SaaS is in beta",
        "name": "is_beta",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Last run was or was not within the last 'value' days. Format: 'was value' or 'was not "
        "value' or 'value' (implies 'was value'). 'was not' includes never run",
        "name": "last_run",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Integration progress (0-100). Format: 'less than value', 'greater than value', 'is "
        "equal to value' or 'value' (implies 'is equal to value')",
        "name": "integration_progress",
        "in": "query"
      }
    ]
  ],
  [
    "SaveIntegrationV3",
    "POST",
    "/saas-security/entities/integrations/v3",
    "POST Update or Create an Integration",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetActivityMonitorV3",
    "GET",
    "/saas-security/entities/monitor/v3",
    "GET Activity Monitor",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Integration ID",
        "name": "integration_id",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Actor",
        "name": "actor",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of categories",
        "name": "category",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Comma separated list of projections",
        "name": "projection",
        "in": "query"
      },
      {
        "type": "string",
        "format": "date-time",
        "description": "From Date",
        "name": "from_date",
        "in": "query"
      },
      {
        "type": "string",
        "format": "date-time",
        "description": "To Date",
        "name": "to_date",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "Max number of logs to fetch",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "Number of logs to skip",
        "name": "skip",
        "in": "query"
      }
    ]
  ],
  [
    "GetSupportedSaasV3",
    "GET",
    "/saas-security/entities/supported-saas/v3",
    "GET Supported SaaS",
    "saas_security",
    [
      {
        "type": "string",
        "description": "SaaS ID",
        "name": "id",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Include creation_schema: credential flags ('require', 'show' or '' = not offered), "
        "extra fields, and additional_steps that can only be completed in the Falcon UI",
        "name": "include_schema",
        "in": "query"
      }
    ]
  ],
  [
    "GetSystemLogsV3",
    "GET",
    "/saas-security/entities/system-logs/v3",
    "GET System Logs",
    "saas_security",
    [
      {
        "type": "string",
        "format": "date-time",
        "description": "From Date (in YYYY-MM-DD format)",
        "name": "from_date",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "format": "date-time",
        "description": "To Date (in YYYY-MM-DD format)",
        "name": "to_date",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Fetch Total Count?",
        "name": "total_count",
        "in": "query"
      }
    ]
  ],
  [
    "GetSystemUsersV3",
    "GET",
    "/saas-security/entities/system-users/v3",
    "GET System Users",
    "saas_security",
    []
  ],
  [
    "GetUserJournalV3",
    "GET",
    "/saas-security/entities/user-journal/v3",
    "GET User Journal",
    "saas_security",
    [
      {
        "type": "string",
        "description": "User item identity (email / login name)",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Filter by entry author: a full or partial creator name, a creator email address, or an API client id",
        "name": "author",
        "in": "query"
      }
    ]
  ],
  [
    "CreateUserJournalCommentV3",
    "POST",
    "/saas-security/entities/user-journal/v3",
    "POST User Journal Comment",
    "saas_security",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetUserInventoryV3",
    "GET",
    "/saas-security/entities/users/v3",
    "GET User Inventory",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Comma separated integration ID's",
        "name": "integration_id",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Email",
        "name": "email",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Privileged Only",
        "name": "privileged_only",
        "in": "query"
      }
    ]
  ],
  [
    "GetVendorDetails",
    "GET",
    "/saas-security/entities/vendor-details/v3",
    "GET Vendor Details",
    "saas_security",
    [
      {
        "type": "string",
        "description": "Vendor primary domain (exact match), e.g. slack.com",
        "name": "primary_domain",
        "in": "query",
        "required": True
      },
      {
        "type": "integer",
        "description": "The maximum number of objects to return",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The starting index of the results",
        "name": "offset",
        "in": "query"
      }
    ]
  ]
]
