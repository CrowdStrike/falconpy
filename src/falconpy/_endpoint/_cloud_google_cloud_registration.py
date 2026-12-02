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

_cloud_google_cloud_registration_endpoints = [
  [
    "cloud_registration_gcp_get_entities",
    "GET",
    "/cloud-security-registration-google-cloud/entities/accounts/v1",
    "Retrieve all GCP entities (organizations, folders, projects) grouped by type with support for FQL "
    "filtering, sorting, and pagination.",
    "cloud_google_cloud_registration",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "Google Cloud Registration IDs to filter by",
        "name": "ids",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL (Falcon Query Language) string for filtering results. Allowed filters are "
        "entity_type, entity_id, entity_name, registration_id, registration_name, registration_scope, parent_id, "
        "project_number, ioa_status, iom_status, dspm_status, vulnerability_scanning_status, created, updated",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Field and direction for sorting results (e.g., 'created|desc'). Sorting applies across "
        "all entity types before grouping.",
        "name": "sort",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 100,
        "maximum": 500,
        "minimum": 0,
        "description": "Maximum number of records to return (default: 100, max: 500). Limit applies across all entity types.",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 0,
        "minimum": 0,
        "description": "Starting index of result",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "boolean",
        "default": False,
        "description": "Include entities with any registration status (default: false)",
        "name": "include_all_statuses",
        "in": "query"
      }
    ]
  ],
  [
    "cloud_registration_gcp_trigger_health_check",
    "POST",
    "/cloud-security-registration-google-cloud/entities/registration-scans/v1",
    "Trigger health check scan for GCP registrations",
    "cloud_google_cloud_registration",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "GCP Registration IDs",
        "name": "ids",
        "in": "query"
      }
    ]
  ],
  [
    "cloud_registration_gcp_get_registration",
    "GET",
    "/cloud-security-registration-google-cloud/entities/registrations/v1",
    "Retrieve a Google Cloud Registration.",
    "cloud_google_cloud_registration",
    [
      {
        "type": "string",
        "description": "Google Cloud Registration ID",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "cloud_registration_gcp_put_registration",
    "PUT",
    "/cloud-security-registration-google-cloud/entities/registrations/v1",
    "Creates/Updates a Google Cloud Registration.",
    "cloud_google_cloud_registration",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "cloud_registration_gcp_create_registration",
    "POST",
    "/cloud-security-registration-google-cloud/entities/registrations/v1",
    "Create a Google Cloud Registration.",
    "cloud_google_cloud_registration",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "cloud_registration_gcp_delete_registration",
    "DELETE",
    "/cloud-security-registration-google-cloud/entities/registrations/v1",
    "Deletes a Google Cloud Registration and returns the deleted registration in the response body.",
    "cloud_google_cloud_registration",
    [
      {
        "type": "string",
        "description": "Google Cloud Registration ID",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "cloud_registration_gcp_update_registration",
    "PATCH",
    "/cloud-security-registration-google-cloud/entities/registrations/v1",
    "Update a Google Cloud Registration.",
    "cloud_google_cloud_registration",
    [
      {
        "type": "string",
        "description": "Google Cloud Registration ID",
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
    "cloud_registration_gcp_post_infra_manager_script",
    "POST",
    "/cloud-security-registration-google-cloud/entities/scripts-infra-manager/v1",
    "Generate Google Cloud Infrastructure Manager deployment commands",
    "cloud_google_cloud_registration",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "cloud_registration_gcp_post_terraform_script",
    "POST",
    "/cloud-security-registration-google-cloud/entities/scripts-terraform/v1",
    "Generate Google Cloud Terraform deployment scripts (zip files)",
    "cloud_google_cloud_registration",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "cloud_registration_gcp_get_user_scripts_download",
    "GET",
    "/cloud-security-registration-google-cloud/entities/user-scripts-download/v1",
    "Return a script for customer to run in their cloud environment to grant access to their GCP environment "
    "as a downloadable attachment",
    "cloud_google_cloud_registration",
    [
      {
        "type": "string",
        "description": "GCP parent type filter (organization, folder, project)",
        "name": "parent_type",
        "in": "query"
      },
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "Parent entity IDs to filter by; repeat the parameter for each ID",
        "name": "ids",
        "in": "query"
      }
    ]
  ],
  [
    "cloud_registration_gcp_check_workspace_availability",
    "GET",
    "/cloud-security-registration-google-workspace/entities/availability/v1",
    "Report whether a Google Workspace customer ID or organization ID is already registered",
    "cloud_google_cloud_registration",
    [
      {
        "type": "string",
        "description": "Google Workspace customer ID to check. A match blocks registration.",
        "name": "customer_id",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Google Cloud organization ID to check. A match is registered only when its Google "
        "Workspace is complete.",
        "name": "organization_id",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Google Cloud registration ID being edited. A match on this registration is reported as "
        "not registered.",
        "name": "exclude_gcp_registration_id",
        "in": "query"
      }
    ]
  ],
  [
    "cloud_registration_gcp_delete_workspace_registration",
    "DELETE",
    "/cloud-security-registration-google-workspace/entities/registrations/v1",
    "Deletes the Google Workspace registration attached to a Google Cloud Registration, and returns the "
    "deleted Workspace in the response body. The Google Cloud Registration itself is not affected.",
    "cloud_google_cloud_registration",
    [
      {
        "type": "string",
        "description": "Google Cloud Registration ID the Google Workspace is attached to",
        "name": "gcp_registration_id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "cloud_registration_gcp_post_workspace_infra_manager_script",
    "POST",
    "/cloud-security-registration-google-workspace/entities/scripts-infra-manager/v1",
    "Generate Google Workspace Infrastructure Manager deployment commands",
    "cloud_google_cloud_registration",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "cloud_registration_gcp_post_workspace_terraform_script",
    "POST",
    "/cloud-security-registration-google-workspace/entities/scripts-terraform/v1",
    "Generate Google Workspace Terraform deployment scripts (zip file)",
    "cloud_google_cloud_registration",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ]
]
