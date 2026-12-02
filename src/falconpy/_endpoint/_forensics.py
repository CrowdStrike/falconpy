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

_forensics_endpoints = [
  [
    "GetCollectionCountsByV1",
    "GET",
    "/forensics/aggregate/collection-counts-by/v1",
    "Get Collection counts by field names: collection_tag and state",
    "forensics",
    [
      {
        "type": "string",
        "description": "FQL filter",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Limit",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Offset",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "collection_tag|asc",
          "collection_tag|desc",
          "state|asc",
          "state|desc"
        ],
        "description": "Sort",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "GetCombinedCollectionsV1",
    "GET",
    "/forensics/combined/collections/v1",
    "Get Collections with given IDs, Platform, Agent/Collector IDs, States",
    "forensics",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Collection IDs",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Limit",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Offset",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "deadline|asc",
          "deadline|desc",
          "id|asc",
          "id|desc",
          "priority|asc",
          "priority|desc",
          "state|asc",
          "state|desc",
          "modified_timestamp|asc",
          "modified_timestamp|desc"
        ],
        "description": "Sort",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "GetCombinedCollectorsV1",
    "GET",
    "/forensics/combined/collectors/v1",
    "Get collectors for the given Customer ID",
    "forensics",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Collector IDs",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Limit",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Offset",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          None,
          "aid|asc",
          "aid|desc",
          "ffcid|asc",
          "ffcid|desc",
          "platform|asc",
          "platform|desc",
          "modified_timestamp|asc",
          "modified_timestamp|desc",
          "seen_timestamp|asc",
          "seen_timestamp|desc",
          "state|asc",
          "state|desc"
        ],
        "description": "Sort",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "GetCombinedConfigsV1",
    "GET",
    "/forensics/combined/configurations/v1",
    "Get Configurations for the given Customer ID",
    "forensics",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Configuration IDs",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Limit",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Offset",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          None,
          "id|asc",
          "id|desc",
          "name|asc",
          "name|desc",
          "modified_timestamp|asc",
          "modified_timestamp|desc"
        ],
        "description": "Sort",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "GetCombinedTemplatesV1",
    "GET",
    "/forensics/combined/templates/v1",
    "Get Templates with the given IDs",
    "forensics",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Template IDs",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Limit",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Offset",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "id|asc",
          "id|desc",
          "name|asc",
          "name|desc",
          "modified_timestamp|asc",
          "modified_timestamp|desc"
        ],
        "description": "Sort",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "ValidateCollectionV1",
    "POST",
    "/forensics/entities/collections-validate/v1",
    "Validates a configuration collection",
    "forensics",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetCollectionsV1",
    "GET",
    "/forensics/entities/collections/v1",
    "Get Collections with given IDs, Platform, Agent/Collector IDs, States",
    "forensics",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Collection IDs",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "windows",
          "linux",
          "mac"
        ],
        "description": "Platform",
        "name": "platform",
        "in": "query"
      },
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Agent IDs",
        "name": "aids",
        "in": "query"
      },
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Falcon Forensics Collector IDs",
        "name": "ffcids",
        "in": "query"
      },
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Falcon Forensics Collection States",
        "name": "states",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "deadline|asc",
          "deadline|desc",
          "id|asc",
          "id|desc",
          "priority|asc",
          "priority|desc",
          "state|asc",
          "state|desc",
          "modified_timestamp|asc",
          "modified_timestamp|desc"
        ],
        "description": "Sort",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "PutCollectionsV1",
    "PUT",
    "/forensics/entities/collections/v1",
    "Update Collections",
    "forensics",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "PostCollectionsV1",
    "POST",
    "/forensics/entities/collections/v1",
    "Create Collections",
    "forensics",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeleteCollectionsV1",
    "DELETE",
    "/forensics/entities/collections/v1",
    "Cancel Collections",
    "forensics",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Collection IDs",
        "name": "ids",
        "in": "query"
      }
    ]
  ],
  [
    "PostDeployV1",
    "POST",
    "/forensics/entities/collectors-deploy/v1",
    "deploy collector to managed endpoints",
    "forensics",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "PostCollectorsV1",
    "POST",
    "/forensics/entities/collectors-shutdown/v1",
    "shutdown collectors with self_destruct option",
    "forensics",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetCollectorsV1",
    "GET",
    "/forensics/entities/collectors/v1",
    "Get collectors",
    "forensics",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Collector IDs",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "windows",
          "linux",
          "mac"
        ],
        "description": "Platform",
        "name": "platform",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          None,
          "aid|asc",
          "aid|desc",
          "ffcid|asc",
          "ffcid|desc",
          "platform|asc",
          "platform|desc",
          "modified_timestamp|asc",
          "modified_timestamp|desc",
          "seen_timestamp|asc",
          "seen_timestamp|desc",
          "state|asc",
          "state|desc"
        ],
        "description": "Sort",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "GetConfigDownloadV1",
    "GET",
    "/forensics/entities/configuration-download/v1",
    "Download offline Configuration file using ID",
    "forensics",
    [
      {
        "type": "string",
        "description": "Configuration ID",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "type": "string",
        "description": "Configuration Collection Tag",
        "name": "collection_tag",
        "in": "query"
      },
      {
        "type": "boolean",
        "description": "Self-Destruct config",
        "name": "self_destruct",
        "in": "query"
      }
    ]
  ],
  [
    "ValidateConfigV1",
    "POST",
    "/forensics/entities/configurations-validate/v1",
    "Validates a custom configuration",
    "forensics",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetConfigsV1",
    "GET",
    "/forensics/entities/configurations/v1",
    "Get Configurations with the given IDs",
    "forensics",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Configuration IDs",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "PutConfigsV1",
    "PUT",
    "/forensics/entities/configurations/v1",
    "Creates or replaces an existing custom configuration",
    "forensics",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "PostConfigsV1",
    "POST",
    "/forensics/entities/configurations/v1",
    "Creates a new custom configuration",
    "forensics",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeleteConfigsV1",
    "DELETE",
    "/forensics/entities/configurations/v1",
    "Retires a custom configuration",
    "forensics",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Configuration IDs",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetTemplatesV1",
    "GET",
    "/forensics/entities/templates/v1",
    "Get Templates with the given IDs",
    "forensics",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Template IDs",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "SearchCollectionsV1",
    "GET",
    "/forensics/queries/collections/v1",
    "Search Collections for the given Customer ID and/or Platform in states",
    "forensics",
    [
      {
        "type": "string",
        "enum": [
          "windows",
          "linux",
          "mac"
        ],
        "description": "Platform",
        "name": "platform",
        "in": "query"
      },
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Falcon Forensics Collection States",
        "name": "states",
        "in": "query"
      },
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Agent IDs",
        "name": "aids",
        "in": "query"
      },
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "csv",
        "description": "Falcon Forensics Collector IDs",
        "name": "ffcids",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Limit",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Offset",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "deadline|asc",
          "deadline|desc",
          "id|asc",
          "id|desc",
          "priority|asc",
          "priority|desc",
          "state|asc",
          "state|desc",
          "modified_timestamp|asc",
          "modified_timestamp|desc"
        ],
        "description": "Sort",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "SearchCollectorsV1",
    "GET",
    "/forensics/queries/collectors/v1",
    "Search Collectors for the given Customer ID and Platform",
    "forensics",
    [
      {
        "type": "string",
        "enum": [
          "windows",
          "linux",
          "mac"
        ],
        "description": "Platform",
        "name": "platform",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL filter",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Limit",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Offset",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          None,
          "aid|asc",
          "aid|desc",
          "ffcid|asc",
          "ffcid|desc",
          "platform|asc",
          "platform|desc",
          "modified_timestamp|asc",
          "modified_timestamp|desc",
          "seen_timestamp|asc",
          "seen_timestamp|desc"
        ],
        "description": "Sort",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "SearchConfigsV1",
    "GET",
    "/forensics/queries/configurations/v1",
    "Search Configurations for the given Customer ID",
    "forensics",
    [
      {
        "type": "string",
        "description": "FQL filter",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Limit",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Offset",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "id|asc",
          "id|desc",
          "name|asc",
          "name|desc",
          "modified_timestamp|asc",
          "modified_timestamp|desc"
        ],
        "description": "Sort",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "SearchTemplatesV1",
    "GET",
    "/forensics/queries/templates/v1",
    "Search Templates",
    "forensics",
    [
      {
        "type": "string",
        "description": "FQL filter",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Limit",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Offset",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "id|asc",
          "id|desc",
          "name|asc",
          "name|desc",
          "modified_timestamp|asc",
          "modified_timestamp|desc"
        ],
        "description": "Sort",
        "name": "sort",
        "in": "query"
      }
    ]
  ]
]
