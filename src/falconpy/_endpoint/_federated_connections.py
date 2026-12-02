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

_federated_connections_endpoints = [
  [
    "PostFederatedConnectionsConfig",
    "POST",
    "/ngsiem/entities/federated-connections-config/v1",
    "Create configuration for a federated connection",
    "federated_connections",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeleteFederatedConnectionsConfig",
    "DELETE",
    "/ngsiem/entities/federated-connections-config/v1",
    "Delete configuration for a federated connection",
    "federated_connections",
    [
      {
        "type": "string",
        "description": "Connection ID to delete configuration for",
        "name": "connection_id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "PatchFederatedConnectionsConfig",
    "PATCH",
    "/ngsiem/entities/federated-connections-config/v1",
    "Update configuration for a federated connection",
    "federated_connections",
    [
      {
        "type": "string",
        "description": "Connection ID to update configuration for",
        "name": "connection_id",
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
    "CreateFederatedConnection",
    "POST",
    "/ngsiem/entities/federated-connections-schemas/v1",
    "Create a federated connection",
    "federated_connections",
    [
      {
        "description": "Connection to create",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "UpdateFederatedConnection",
    "PATCH",
    "/ngsiem/entities/federated-connections-schemas/v1",
    "Update a federated connection",
    "federated_connections",
    [
      {
        "type": "string",
        "description": "ID of the federated connection to update",
        "name": "id",
        "in": "query",
        "required": True
      },
      {
        "description": "Fields to update. Omitted fields are left unchanged.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "GetFederatedConnectionsByIDs",
    "GET",
    "/ngsiem/entities/federated-connections/v1",
    "Get details of federated connections by ID",
    "federated_connections",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "IDs of the federated connections to get. Up to 100 IDs.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "DeleteFederatedConnectionByID",
    "DELETE",
    "/ngsiem/entities/federated-connections/v1",
    "Delete a federated connection",
    "federated_connections",
    [
      {
        "type": "string",
        "description": "ID of the federated connection to delete",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "QueryFederatedConnectionIDs",
    "GET",
    "/ngsiem/queries/federated-connections/v1",
    "Search for federated connections and return their IDs",
    "federated_connections",
    [
      {
        "type": "integer",
        "description": "Zero-based index of the first result to return. Use with limit to page through results.",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "integer",
        "description": "Maximum number of results to return. [1-500]",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Field to sort results by, optionally followed by a direction of asc or desc. Supported "
        "fields: name, vendor_name, status, status_last_updated_at, created_at, updated_at. Example: name|desc",
        "name": "sort",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL expression to filter results by",
        "name": "filter",
        "in": "query"
      }
    ]
  ]
]
