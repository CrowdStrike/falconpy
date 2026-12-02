"""Internal API endpoint constant library (deprecated operations)."""

_browser_security_endpoints = [
  [
    "GetAuditLogsMixin0",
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
    "UpdateRuleMixin0",
    "PATCH",
    "/seraphic-enterprise-browser/entities/rules/v1",
    "Partial-update a rule (extensions, targets, destination groups, status).",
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
