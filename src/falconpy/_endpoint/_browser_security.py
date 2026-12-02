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

_browser_security_endpoints = [
  [
    "CombinedQueryAgents",
    "POST",
    "/seraphic-enterprise-browser/combined/agents/v1",
    "Query agents and return their details in a single call. limit accepts up to 2500.",
    "browser_security",
    [
      {
        "description": "Filter, sort and pagination for the agent search. limit accepts up to 2500.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "CombinedQueryAuditLogEntries",
    "POST",
    "/seraphic-enterprise-browser/combined/audit-logs/v1",
    "Query audit logs and return their details in a single call.",
    "browser_security",
    [
      {
        "description": "Filter, sort and pagination for the audit-log search. start and end are required; "
        "console rejects a body without them. Returns the matching entries themselves, as one page object in "
        "resources[0].",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "CombinedQueryBrowserExtensions",
    "POST",
    "/seraphic-enterprise-browser/combined/browser-extensions/v1",
    "Query browser extensions and return their details in a single call.",
    "browser_security",
    [
      {
        "description": "Filter, sort and pagination for the browser-extension inventory search. limit accepts "
        "up to 1000, and search is a case-insensitive substring match. Returns the matching extensions themselves, one "
        "record per element of resources.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "ActivateAgents",
    "POST",
    "/seraphic-enterprise-browser/entities/agent-activation/v1",
    "Activate agents by ID.",
    "browser_security",
    [
      {
        "description": "The IDs of the agents to activate. Required, must be non-empty.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeactivateAgents",
    "POST",
    "/seraphic-enterprise-browser/entities/agent-deactivation/v1",
    "Deactivate agents by ID.",
    "browser_security",
    [
      {
        "description": "The IDs of the agents to deactivate. Required, must be non-empty.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "ApplyAgentTasks",
    "POST",
    "/seraphic-enterprise-browser/entities/agent-tasks/v1",
    "Apply tasks to a Seraphic Enterprise Browser agent.",
    "browser_security",
    [
      {
        "type": "string",
        "description": "The agent ID to apply the tasks to.",
        "name": "agent_id",
        "in": "query",
        "required": True
      },
      {
        "description": "The actions to queue on the agent, and an optional ttlHours (default 72, range 1-168). "
        " Each action is one of remove_browsing_data, close_all_windows, refresh_all_tabs or dispatch_notification; its "
        "args depend on the action type.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetAgents",
    "GET",
    "/seraphic-enterprise-browser/entities/agents/v1",
    "Retrieve agents by ID.",
    "browser_security",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "The IDs of the agents to retrieve. Comma-separate several IDs.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetAuditLogEntries",
    "GET",
    "/seraphic-enterprise-browser/entities/audit-logs/v1",
    "Retrieve audit log entries by ID.",
    "browser_security",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "The IDs of the audit log to retrieve. Comma-separate several IDs.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetBrowserExtensions",
    "GET",
    "/seraphic-enterprise-browser/entities/browser-extensions/v1",
    "Retrieve browser extensions by ID. An ID that does not resolve is reported in errors[] with code 404.",
    "browser_security",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "The IDs of the browser extensions to retrieve. Comma-separate several IDs. At most 100 "
        "IDs per request; more is a 400.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetDestinationGroups",
    "GET",
    "/seraphic-enterprise-browser/entities/destination-groups/v1",
    "Retrieve destination groups by ID.",
    "browser_security",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "The IDs of the destination groups to retrieve. Comma-separate several IDs.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "CreateDestinationGroup",
    "POST",
    "/seraphic-enterprise-browser/entities/destination-groups/v1",
    "Create a destination group.",
    "browser_security",
    [
      {
        "description": "The destination group to create. name is required; the IP, domain, country and "
        "classification lists are all optional and combine into one group.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeleteDestinationGroup",
    "DELETE",
    "/seraphic-enterprise-browser/entities/destination-groups/v1",
    "Delete a destination group.",
    "browser_security",
    [
      {
        "type": "string",
        "description": "The ID of the destination group to delete.",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "UpdateDestinationGroup",
    "PATCH",
    "/seraphic-enterprise-browser/entities/destination-groups/v1",
    "Partial-update a destination group.",
    "browser_security",
    [
      {
        "type": "string",
        "description": "The ID of the destination group.",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "description": "The fields to change on the destination group. Every field is optional; only those "
        "present are updated.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "ClassifyDomains",
    "POST",
    "/seraphic-enterprise-browser/entities/domain-classifications/v1",
    "Classify domains via the Seraphic Enterprise Browser classification engine.",
    "browser_security",
    [
      {
        "description": "The domains to classify. At least one domain is required.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetExtensionAnalysis",
    "GET",
    "/seraphic-enterprise-browser/entities/extension-analysis/v1",
    "Retrieve browser-extension risk analysis by store and extension ID.",
    "browser_security",
    [
      {
        "type": "string",
        "enum": [
          "google",
          "mozilla",
          "microsoft",
          "apple",
          "opera"
        ],
        "description": "The store the extension is published in. ",
        "name": "store",
        "in": "query",
        "required": True
      },
      {
        "type": "string",
        "description": "The ID of the extension to analyze. This is the store's own extension ID.",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetRules",
    "GET",
    "/seraphic-enterprise-browser/entities/rules/v1",
    "Retrieve rules by ID.",
    "browser_security",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "The IDs of the rules to retrieve. Comma-separate several IDs.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "UpdateBrowserRule",
    "PATCH",
    "/seraphic-enterprise-browser/entities/rules/v1",
    "Partial-update a rule (extensions, targets, destination groups, status).",
    "browser_security",
    [
      {
        "type": "string",
        "description": "The ID of the rule.",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "description": "The changes to apply. Each field is an independent partial update — extension IDs and "
        "names to add or remove, target and destination-group changes, and activation status. These are not applied "
        "transactionally; a combined body can half-apply.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetSensitiveDataProfiles",
    "GET",
    "/seraphic-enterprise-browser/entities/sensitive-data-profiles/v1",
    "Retrieve sensitive data profiles by ID, with the rules that reference them.",
    "browser_security",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "The IDs of the sensitive data profiles to retrieve. Comma-separate several IDs.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "CreateSensitiveDataProfile",
    "POST",
    "/seraphic-enterprise-browser/entities/sensitive-data-profiles/v1",
    "Create a sensitive data profile.",
    "browser_security",
    [
      {
        "description": "The sensitive data profile to create. name is required and must be at least 2 "
        "characters. At least one predefined PII or custom regex is required, and each custom regex must be a valid "
        "regular expression.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeleteSensitiveDataProfile",
    "DELETE",
    "/seraphic-enterprise-browser/entities/sensitive-data-profiles/v1",
    "Delete a sensitive data profile.",
    "browser_security",
    [
      {
        "type": "string",
        "description": "The ID of the sensitive data profile to delete.",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "UpdateSensitiveDataProfile",
    "PATCH",
    "/seraphic-enterprise-browser/entities/sensitive-data-profiles/v1",
    "Partial-update a sensitive data profile.",
    "browser_security",
    [
      {
        "type": "string",
        "description": "The ID of the sensitive data profile to update.",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "description": "The fields to change on the sensitive data profile. Every field is optional, but at "
        "least one must be present or console rejects the request. custom_regex and predefined_piis each replace the "
        "profile's whole list, and an empty array is rejected with 400. Each custom regex must be a valid regular "
        "expression.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeleteSensitiveDataProfiles",
    "DELETE",
    "/seraphic-enterprise-browser/entities/sensitive-data-profiles/v2",
    "Delete sensitive data profiles by ID.",
    "browser_security",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "The IDs of the sensitive data profiles to delete. Comma-separate several IDs. Each ID "
        "is deleted on its own: one that does not resolve, or that rules still use, is reported in the response's "
        "errors array rather than failing the call.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetTenantSettings",
    "GET",
    "/seraphic-enterprise-browser/entities/tenant-settings/v1",
    "Retrieve Seraphic Enterprise Browser tenant settings.",
    "browser_security",
    []
  ],
  [
    "GetUrlDomainLists",
    "GET",
    "/seraphic-enterprise-browser/entities/url-domain-lists/v1",
    "Retrieve URL/domain integration lists by ID.",
    "browser_security",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "The IDs of the URL/domain integrations to retrieve. Comma-separate several IDs.",
        "name": "ids",
        "in": "query",
        "required": True
      },
      {
        "type": "integer",
        "description": "The number of list entries to skip before returning results. Default 0.",
        "name": "skip",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "The maximum number of list entries to return. Default 50.",
        "name": "limit",
        "in": "query"
      }
    ]
  ],
  [
    "AddUrlDomainList",
    "POST",
    "/seraphic-enterprise-browser/entities/url-domain-lists/v1",
    "Add URLs and domains to an integration list.",
    "browser_security",
    [
      {
        "description": "The integration to add to, and the URLs and domains to add. Both fields are required "
        "and urls must be non-empty.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeleteUrlDomainList",
    "DELETE",
    "/seraphic-enterprise-browser/entities/url-domain-lists/v1",
    "Delete URLs and domains from an integration list.",
    "browser_security",
    [
      {
        "type": "string",
        "description": "The ID of the URL/domain integration.",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "description": "The integration to remove from, and the URLs and domains to remove. Both fields are "
        "required and urls must be non-empty.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "QueryAgents",
    "POST",
    "/seraphic-enterprise-browser/queries/agents/v1",
    "Query agent IDs by filter, sort and pagination. limit accepts up to 1000.",
    "browser_security",
    [
      {
        "description": "Filter, sort and pagination for the agent search. limit accepts up to 1000.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "QueryAuditLogEntries",
    "POST",
    "/seraphic-enterprise-browser/queries/audit-logs/v1",
    "Query audit log IDs by filter, sort and pagination.",
    "browser_security",
    [
      {
        "description": "Filter, sort and pagination for the audit-log search. start and end are required; "
        "console rejects a body without them. Returns matching entry IDs, which the entities operation then resolves to "
        "records.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "QueryBrowserExtensions",
    "POST",
    "/seraphic-enterprise-browser/queries/browser-extensions/v1",
    "Query browser extension IDs by filter, sort and pagination.",
    "browser_security",
    [
      {
        "description": "Filter, sort and pagination for the browser-extension inventory search. limit accepts "
        "up to 1000, and search is a case-insensitive substring match. Returns matching extension IDs, which the "
        "entities operation then resolves to records, up to 100 IDs per request.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "QueryDestinationGroups",
    "POST",
    "/seraphic-enterprise-browser/queries/destination-groups/v1",
    "Query destination groups by filter, sort and pagination.",
    "browser_security",
    [
      {
        "description": "Filter, sort, pagination and name exclusions for the destination-group search.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "QueryRulesByCategory",
    "POST",
    "/seraphic-enterprise-browser/queries/rules/v1",
    "Query rules within a category by filter, sort and pagination.",
    "browser_security",
    [
      {
        "type": "string",
        "enum": [
          "general",
          "protection",
          "sessions_and_credentials",
          "content_governance",
          "dlp",
          "privacy",
          "it_hygiene",
          "telemetry",
          "proxy",
          "extensions",
          "applications"
        ],
        "description": "The rule category to query.",
        "name": "category",
        "in": "query",
        "required": True
      },
      {
        "description": "Filter, advanced filter, rule-ID selection, sort and pagination for the rule search. "
        "Applies within the category given in the query string.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "QuerySensitiveDataProfiles",
    "POST",
    "/seraphic-enterprise-browser/queries/sensitive-data-profiles/v1",
    "Query sensitive data profiles by filter, sort and pagination.",
    "browser_security",
    [
      {
        "description": "Filter, advanced filter, sort, pagination and profile-ID exclusions for the sensitive-"
        "data-profile search.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "ClassifyDomains",
    "POST",
    "/seraphic-enterprise-browser/combined/domain-classifications/v1",
    "Classify domains via the Seraphic Enterprise Browser classification engine.",
    "browser_security",
    [
      {
        "description": "The domains to classify. At least one domain is required.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetAuditLogsMixin0",
    "GET",
    "/seraphic-enterprise-browser/entities/audit-logs/v1",
    "DECOMMISSIONED: Retrieve audit log entries by ID.",
    "browser_security",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "One or more resource IDs.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "QueryRulesMixin0",
    "POST",
    "/seraphic-enterprise-browser/queries/rules/v1",
    "DECOMMISSIONED: Query rules within a category by filter, sort and pagination.",
    "browser_security",
    [
      {
        "type": "string",
        "enum": [
          "general",
          "protection",
          "sessions_and_credentials",
          "content_governance",
          "dlp",
          "privacy",
          "it_hygiene",
          "telemetry",
          "proxy",
          "extensions",
          "applications"
        ],
        "description": "The rule category to query.",
        "name": "category",
        "in": "query",
        "required": True
      },
      {
        "description": "Filter, advanced filter, rule-ID selection, sort and pagination for the rule search. "
        "Applies within the category given in the query string.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "UpdateRuleMixin0",
    "PATCH",
    "/seraphic-enterprise-browser/entities/rules/v1",
    "DECOMMISSIONED: Partial-update a rule (extensions, targets, destination groups, status).",
    "browser_security",
    [
      {
        "type": "string",
        "description": "The resource ID.",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "description": "The changes to apply. Each field is an independent partial update — extension IDs and "
        "names to add or remove, target and destination-group changes, and activation status. These are not applied "
        "transactionally; a combined body can half-apply.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ]
]
