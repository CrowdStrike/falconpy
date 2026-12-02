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

_user_management_endpoints = [
  [
    "aggregateUsersV1",
    "POST",
    "/user-management/aggregates/users/v1",
    "Get host aggregates as specified via json in request body.",
    "user_management",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "aggregateUsersV2",
    "POST",
    "/user-management/aggregates/users/v2",
    "Get user aggregates including external users as specified via json in request body.",
    "user_management",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      },
      {
        "type": "string",
        "enum": [
          "internal",
          "external"
        ],
        "description": "Filter results by user type (internal or external). Omit to return all users.",
        "name": "user_type",
        "in": "query"
      }
    ]
  ],
  [
    "combinedUserRolesV1",
    "GET",
    "/user-management/combined/user-roles/v1",
    "Deprecated : Please use CombinedUserRolesV2. Get User Grant(s). This endpoint lists both direct as well "
    "as flight control grants between a User and a Customer.",
    "user_management",
    [
      {
        "type": "string",
        "description": "User UUID to get available roles for.",
        "name": "user_uuid",
        "in": "query",
        "required": True
      },
      {
        "type": "string",
        "description": "Customer ID to get grants for. Empty CID would result in Role IDs for user against "
        "current CID in view.",
        "name": "cid",
        "in": "query"
      },
      {
        "type": "boolean",
        "default": False,
        "description": "Specifies if to request direct Only role grants or all role grants between user and "
        "CID (specified in query params)",
        "name": "direct_only",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Filter using a query in Falcon Query Language (FQL). Supported filters: expires_at, "
        "role_id, role_name",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 0,
        "minimum": 0,
        "description": "The offset to start retrieving records from",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 100,
        "maximum": 500,
        "minimum": 1,
        "description": "The maximum records to return. [1-500]",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "role_name|asc",
        "enum": [
          "cid",
          "cid|asc",
          "cid|desc",
          "expires_at",
          "expires_at|asc",
          "expires_at|desc",
          "role_name",
          "role_name|asc",
          "role_name|desc",
          "type",
          "type|asc",
          "type|desc",
          "user_uuid",
          "user_uuid|asc",
          "user_uuid|desc"
        ],
        "description": "The property to sort by",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "CombinedUserRolesV2",
    "GET",
    "/user-management/combined/user-roles/v2",
    "Get User Grant(s). This endpoint lists both direct as well as flight control grants between a User and a Customer.",
    "user_management",
    [
      {
        "type": "string",
        "description": "User UUID to get available roles for.",
        "name": "user_uuid",
        "in": "query",
        "required": True
      },
      {
        "type": "string",
        "description": "Customer ID to get grants for. Empty CID would result in Role IDs for user against "
        "current CID in view.",
        "name": "cid",
        "in": "query"
      },
      {
        "type": "boolean",
        "default": False,
        "description": "Specifies if to request direct Only role grants or all role grants between user and "
        "CID (specified in query params)",
        "name": "direct_only",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Filter using a query in Falcon Query Language (FQL). Supported filters: expires_at, "
        "role_id, role_name",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 0,
        "minimum": 0,
        "description": "The offset to start retrieving records from",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 100,
        "maximum": 500,
        "minimum": 1,
        "description": "The maximum records to return. [1-500]",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "role_name|asc",
        "enum": [
          "cid",
          "cid|asc",
          "cid|desc",
          "expires_at",
          "expires_at|asc",
          "expires_at|desc",
          "role_name",
          "role_name|asc",
          "role_name|desc",
          "type",
          "type|asc",
          "type|desc",
          "user_uuid",
          "user_uuid|asc",
          "user_uuid|desc"
        ],
        "description": "The property to sort by",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "CombinedUserRolesV3",
    "GET",
    "/user-management/combined/user-roles/v3",
    "Get User Grant(s) including external users. This endpoint lists grants between a User and a Customer, "
    "where the user may be homed in a partner CID.",
    "user_management",
    [
      {
        "type": "string",
        "description": "User UUID to get available roles for.",
        "name": "user_uuid",
        "in": "query",
        "required": True
      },
      {
        "type": "string",
        "description": "Customer ID to get grants for. Empty CID would result in Role IDs for user against "
        "current CID in view.",
        "name": "cid",
        "in": "query"
      },
      {
        "type": "boolean",
        "default": False,
        "description": "Specifies if to request direct Only role grants or all role grants between user and "
        "CID (specified in query params)",
        "name": "direct_only",
        "in": "query"
      },
      {
        "type": "string",
        "description": "Filter using a query in Falcon Query Language (FQL). Supported filters: expires_at, "
        "role_id, role_name",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 0,
        "minimum": 0,
        "description": "The offset to start retrieving records from",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 100,
        "maximum": 500,
        "minimum": 1,
        "description": "The maximum records to return. [1-500]",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "role_name|asc",
        "enum": [
          "cid",
          "cid|asc",
          "cid|desc",
          "expires_at",
          "expires_at|asc",
          "expires_at|desc",
          "role_name",
          "role_name|asc",
          "role_name|desc",
          "type",
          "type|asc",
          "type|desc",
          "user_uuid",
          "user_uuid|asc",
          "user_uuid|desc"
        ],
        "description": "The property to sort by",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "entitiesPermissionGroupsGETV1",
    "POST",
    "/user-management/entities/permission-groups/GET/v1",
    "Get details about permission groups including name and description.",
    "user_management",
    [
      {
        "description": "Maximum of 500 Permission Group IDs can be specified per request.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "entitiesPermissionsGETV1",
    "POST",
    "/user-management/entities/permissions/GET/v1",
    "Get details about permissions including name, description, and which permission groups they belong to.",
    "user_management",
    [
      {
        "description": "Maximum of 500 Permission IDs can be specified per request.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "entitiesRolePermissionsV1",
    "GET",
    "/user-management/entities/role-permissions/v1",
    "Get permission IDs assigned to a given role.",
    "user_management",
    [
      {
        "type": "string",
        "description": "Role ID to get permission IDs for. Find a role ID from queriesRolesV1.",
        "name": "id",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "entitiesRolesGETV2",
    "POST",
    "/user-management/entities/roles/GET/v2",
    "Get info about a role",
    "user_management",
    [
      {
        "type": "string",
        "description": "Customer ID to get available roles for. Empty CID would result in Role IDs for current CID in view.",
        "name": "cid",
        "in": "query"
      },
      {
        "description": "Maximum of 5000 Role IDs can be specified per request.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "entitiesRolesV1",
    "GET",
    "/user-management/entities/roles/v1",
    "Get info about a role",
    "user_management",
    [
      {
        "type": "string",
        "description": "Customer ID to get available roles for. Empty CID would result in Role IDs for current CID in view.",
        "name": "cid",
        "in": "query"
      },
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "ID of a role. Find a role ID from queriesRolesV1.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "userActionV1",
    "POST",
    "/user-management/entities/user-actions/v1",
    "Apply actions to one or more User. Available action names: reset_2fa, reset_password. User UUIDs can be "
    "provided in `ids` param as part of request payload.",
    "user_management",
    [
      {
        "description": "User UUIDs and Action Name params are required. Allowed values for Action Name param "
        "includes 'reset_2fa' and 'reset_password'",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "userAllowedActionsV1",
    "POST",
    "/user-management/entities/user-allowed-actions/v1",
    "Provides the list of actions that can performed on the user on the CID.",
    "user_management",
    [
      {
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "getUserInvitationsGETV1",
    "POST",
    "/user-management/entities/user-invitations/GET/v1",
    "Get one or more external user invitations by ID.",
    "user_management",
    [
      {
        "description": "List of invitation IDs to retrieve.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "userRolesActionV1",
    "POST",
    "/user-management/entities/user-role-actions/v1",
    "Grant or Revoke one or more role(s) to a user against a CID. User UUID, CID and Role ID(s) can be "
    "provided in request payload. Available Action(s) : grant, revoke",
    "user_management",
    [
      {
        "description": "CID, RoleID(s), User UUID and Action are required. Allowed values for Action param "
        "include 'grant' and 'revoke'.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "userRolesActionV2",
    "POST",
    "/user-management/entities/user-role-actions/v2",
    "Grant or Revoke one or more role(s) to a user against a CID. The user can be a regular user or a invited "
    "external user to the CID. User UUID, CID and Role ID(s) can be provided in request payload. Available "
    "Action(s) : assign-role or grant, AND remove-role or revoke",
    "user_management",
    [
      {
        "description": "CID, RoleID(s), User UUID and Action are required. Allowed values for Action param "
        "include 'grant'/'assign-role' and 'revoke'/remove-role'.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "retrieveUsersGETV1",
    "POST",
    "/user-management/entities/users/GET/v1",
    "Get info about users including their name, UID and CID by providing user UUIDs",
    "user_management",
    [
      {
        "description": "Maximum of 5000 User UUIDs can be specified per request.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "retrieveUsersGETV2",
    "POST",
    "/user-management/entities/users/GET/v2",
    "Get info about users including their name, UID, CID and whether they are external by providing user UUIDs",
    "user_management",
    [
      {
        "description": "Maximum of 5000 User UUIDs can be specified per request.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "createUserV1",
    "POST",
    "/user-management/entities/users/v1",
    "Create a new user. After creating a user, assign one or more roles with userRolesActionV1",
    "user_management",
    [
      {
        "type": "boolean",
        "default": False,
        "description": "Validate of user is allowed, but do not create user.",
        "name": "validate_only",
        "in": "query"
      },
      {
        "description": "Attributes for this user. uid (required) is the user's email address, which is their "
        "username in Falcon.\n\nOptional "
        "attributes:\n\n<ul><li>firstName</li><li>lastName</li><li>password</li></ul>\n\nAs a best practice, we "
        "recommend omitting password. If single sign-on is enabled for your customer account, the password attribute is "
        " ignored. If single sign-on is not enabled, we send a user activation request to their email address when you "
        "create the user with no password. The user should use the activation email to set their own password.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "deleteUserV1",
    "DELETE",
    "/user-management/entities/users/v1",
    "Delete a user permanently.",
    "user_management",
    [
      {
        "type": "string",
        "description": "User UUID.",
        "name": "user_uuid",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "updateUserV1",
    "PATCH",
    "/user-management/entities/users/v1",
    "Modify an existing user's first or last name.",
    "user_management",
    [
      {
        "type": "string",
        "description": "user uuid",
        "name": "user_uuid",
        "in": "query",
        "required": True
      },
      {
        "description": "Both firstName and lastName have to specified.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "queriesPermissionsV1",
    "GET",
    "/user-management/queries/permissions/v1",
    "List all permission IDs available to your CID based on product subscriptions.",
    "user_management",
    [
      {
        "type": "integer",
        "default": 0,
        "minimum": 0,
        "description": "The offset to start retrieving records from",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 100,
        "maximum": 5000,
        "minimum": 1,
        "description": "The maximum records to return. [1-5000]",
        "name": "limit",
        "in": "query"
      }
    ]
  ],
  [
    "queriesRolesV1",
    "GET",
    "/user-management/queries/roles/v1",
    "Show role IDs for all roles available in your customer account. For more information on each role, "
    "provide the role ID to entitiesRolesV1.",
    "user_management",
    [
      {
        "type": "string",
        "description": "Customer ID to get available roles for. Defaults to the caller's CID.",
        "name": "cid",
        "in": "query"
      },
      {
        "type": "string",
        "description": "User UUID to scope available roles for. When provided, results are filtered by the "
        "user's authorization for the given action. When omitted, results are scoped to the CID only.",
        "name": "user_uuid",
        "in": "query"
      },
      {
        "type": "string",
        "default": "grant",
        "description": "Determines the intended operation. Available values: grant, revoke. Defaults to grant.",
        "name": "action",
        "in": "query"
      }
    ]
  ],
  [
    "queryUserInvitationsV1",
    "GET",
    "/user-management/queries/user-invitations/v1",
    "Query external user invitation IDs using an FQL filter.",
    "user_management",
    [
      {
        "type": "string",
        "description": "FQL filter expression (e.g. target_cid:'cid-123'+status:'pending').",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "string",
        "description": "FQL sort expression (e.g. created_at.desc).",
        "name": "sort",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 0,
        "minimum": 0,
        "description": "The offset to start retrieving records from.",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 100,
        "maximum": 500,
        "minimum": 1,
        "description": "The maximum records to return. [1-500]",
        "name": "limit",
        "in": "query"
      }
    ]
  ],
  [
    "queryUserV1",
    "GET",
    "/user-management/queries/users/v1",
    "List user IDs for all users in your customer account. For more information on each user, provide the user "
    "ID to retrieveUsersGETV1.",
    "user_management",
    [
      {
        "type": "string",
        "description": "Filter using a query in Falcon Query Language (FQL). Supported filters: assigned_cids, "
        " cid, direct_assigned_cids, factors, first_name, has_temporary_roles, last_name, name, "
        "non_ancestor_assigned_cids, status, temporarily_assigned_cids, uid, uuid",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 0,
        "minimum": 0,
        "description": "The offset to start retrieving records from",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 100,
        "maximum": 500,
        "minimum": 1,
        "description": "The maximum records to return. [1-500]",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "uid|asc",
        "enum": [
          "cid_name",
          "cid_name|asc",
          "cid_name|desc",
          "created_at",
          "created_at|asc",
          "created_at|desc",
          "first_name",
          "first_name|asc",
          "first_name|desc",
          "has_temporary_roles",
          "has_temporary_roles|asc",
          "has_temporary_roles|desc",
          "last_login_at",
          "last_login_at|asc",
          "last_login_at|desc",
          "last_name",
          "last_name|asc",
          "last_name|desc",
          "name",
          "name|asc",
          "name|desc",
          "status",
          "status|asc",
          "status|desc",
          "temporarily_assigned_cids",
          "temporarily_assigned_cids|asc",
          "temporarily_assigned_cids|desc",
          "uid",
          "uid|asc",
          "uid|desc"
        ],
        "description": "The property to sort by",
        "name": "sort",
        "in": "query"
      }
    ]
  ],
  [
    "queryUserV2",
    "GET",
    "/user-management/queries/users/v2",
    "List user IDs for all users in your customer account, including external users who have roles assigned in "
    "your customer account. For more information on each user, provide the user ID to retrieveUsersGETV1.",
    "user_management",
    [
      {
        "type": "string",
        "description": "Filter using a query in Falcon Query Language (FQL). Supported filters: assigned_cids, "
        " cid, direct_assigned_cids, factors, first_name, has_temporary_roles, last_name, name, "
        "non_ancestor_assigned_cids, status, temporarily_assigned_cids, uid, uuid, associated_cids",
        "name": "filter",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 0,
        "minimum": 0,
        "description": "The offset to start retrieving records from",
        "name": "offset",
        "in": "query"
      },
      {
        "type": "integer",
        "default": 100,
        "maximum": 500,
        "minimum": 1,
        "description": "The maximum records to return. [1-500]",
        "name": "limit",
        "in": "query"
      },
      {
        "type": "string",
        "default": "uid|asc",
        "enum": [
          "cid_name",
          "cid_name|asc",
          "cid_name|desc",
          "created_at",
          "created_at|asc",
          "created_at|desc",
          "first_name",
          "first_name|asc",
          "first_name|desc",
          "has_temporary_roles",
          "has_temporary_roles|asc",
          "has_temporary_roles|desc",
          "last_login_at",
          "last_login_at|asc",
          "last_login_at|desc",
          "last_name",
          "last_name|asc",
          "last_name|desc",
          "name",
          "name|asc",
          "name|desc",
          "status",
          "status|asc",
          "status|desc",
          "temporarily_assigned_cids",
          "temporarily_assigned_cids|asc",
          "temporarily_assigned_cids|desc",
          "uid",
          "uid|asc",
          "uid|desc"
        ],
        "description": "The property to sort by",
        "name": "sort",
        "in": "query"
      },
      {
        "type": "string",
        "enum": [
          "internal",
          "external"
        ],
        "description": "Filter results by user type (internal or external). Omit to return all users.",
        "name": "user_type",
        "in": "query"
      }
    ]
  ],
  [
    "GetRoles",
    "GET",
    "/user-roles/entities/user-roles/v1",
    "Deprecated : Please use entitiesRolesV1. Get info about a role",
    "user_management",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "ID of a role. Find a role ID from queriesRolesV1 or queriesRolesV1.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GrantUserRoleIds",
    "POST",
    "/user-roles/entities/user-roles/v1",
    "Deprecated : Please use userRolesActionV1. Assign one or more roles to a user",
    "user_management",
    [
      {
        "type": "string",
        "description": "ID of a user. Find a user's ID from retrieveUser.",
        "name": "user_uuid",
        "in": "query",
        "required": True
      },
      {
        "description": "Role ID(s) of the role you want to assign",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "RevokeUserRoleIds",
    "DELETE",
    "/user-roles/entities/user-roles/v1",
    "Deprecated : Please use userRolesActionV1. Revoke one or more roles from a user",
    "user_management",
    [
      {
        "type": "string",
        "description": "ID of a user. Find a user's ID from retrieveUser.",
        "name": "user_uuid",
        "in": "query",
        "required": True
      },
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "One or more role IDs to revoke. Find a role's ID from queriesRolesV1.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "GetAvailableRoleIds",
    "GET",
    "/user-roles/queries/user-role-ids-by-cid/v1",
    "Deprecated : Please use queriesRolesV1. Show role IDs for all roles available in your customer account. "
    "For more information on each role, provide the role ID to entitiesRolesV1.",
    "user_management",
    []
  ],
  [
    "GetUserRoleIds",
    "GET",
    "/user-roles/queries/user-role-ids-by-user-uuid/v1",
    "Deprecated : Please use combinedUserRolesV1. Show role IDs of roles assigned to a user. For more "
    "information on each role, provide the role ID to entitiesRolesV1.",
    "user_management",
    [
      {
        "type": "string",
        "description": "ID of a user. Find a user's ID from retrieveUser.",
        "name": "user_uuid",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "RetrieveUser",
    "GET",
    "/users/entities/users/v1",
    "Deprecated : Please use retrieveUsersGETV1. Get info about a user",
    "user_management",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "ID of a user. Find a user's ID from queryUserV1.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "retrieveUser",
    "GET",
    "/users/entities/users/v1",
    "Deprecated : Please use retrieveUsersGETV1. Get info about a user",
    "user_management",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "ID of a user. Find a user's ID from retrieveUser.",
        "name": "ids",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "CreateUser",
    "POST",
    "/users/entities/users/v1",
    "Deprecated : Please use createUserV1. Create a new user. After creating a user, assign one or more roles "
    "with GrantUserRoleIds",
    "user_management",
    [
      {
        "description": "Attributes for this user. uid (required) is the user's email address, which is their "
        "username in Falcon.\n\nOptional "
        "attributes:\n\n<ul><li>firstName</li><li>lastName</li><li>password</li></ul>\n\nAs a best practice, we "
        "recommend omitting password. If single sign-on is enabled for your customer account, the password attribute is "
        " ignored. If single sign-on is not enabled, we send a user activation request to their email address when you "
        "create the user with no password. The user should use the activation email to set their own password.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "DeleteUser",
    "DELETE",
    "/users/entities/users/v1",
    "Deprecated : Please use deleteUserV1. Delete a user permanently",
    "user_management",
    [
      {
        "type": "string",
        "description": "ID of a user. Find a user's ID from retrieveUser.",
        "name": "user_uuid",
        "in": "query",
        "required": True
      }
    ]
  ],
  [
    "UpdateUser",
    "PATCH",
    "/users/entities/users/v1",
    "Deprecated : Please use updateUserV1. Modify an existing user's first or last name",
    "user_management",
    [
      {
        "type": "string",
        "description": "ID of a user. Find a user's ID from retrieveUser.",
        "name": "user_uuid",
        "in": "query",
        "required": True
      },
      {
        "description": "Attributes for this user. All attributes (shown below) are optional.",
        "name": "body",
        "in": "body",
        "required": True
      }
    ]
  ],
  [
    "RetrieveEmailsByCID",
    "GET",
    "/users/queries/emails-by-cid/v1",
    "Deprecated : Please use retrieveUsersGETV1. List the usernames (usually an email address) for all users "
    "in your customer account",
    "user_management",
    []
  ],
  [
    "RetrieveUserUUIDsByCID",
    "GET",
    "/users/queries/user-uuids-by-cid/v1",
    "Deprecated : Please use queryUserV1. List user IDs for all users in your customer account. For more "
    "information on each user, provide the user ID to retrieveUser.",
    "user_management",
    []
  ],
  [
    "RetrieveUserUUID",
    "GET",
    "/users/queries/user-uuids-by-email/v1",
    "Deprecated : Please use queryUserV1. Get a user's ID by providing a username (usually an email address)",
    "user_management",
    [
      {
        "type": "array",
        "items": {
          "type": "string"
        },
        "collectionFormat": "multi",
        "description": "A username. This is usually the user's email address, but may vary based on your configuration.",
        "name": "uid",
        "in": "query",
        "required": True
      }
    ]
  ]
]
