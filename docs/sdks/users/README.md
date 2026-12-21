# Tenanted.Users

## Overview

### Available Operations

* [list_users_users_get](#list_users_users_get) - List organization users

## list_users_users_get

List the people attached to one organization: its members, plus anyone who has been invited and has not accepted yet (`status` `PENDING`). Rows are ordered by email. Requires a user credential (an API key is rejected) that is an Owner or Admin of the organization. Select a client organization with `Organization-Id`; omit `Organization-Id` when the bearer is an Owner or Admin of exactly one portfolio to list the partner firm team instead. Pass `limit` and the opaque `cursor` from a prior response's `nextCursor` to page forward; `hasMore` is false on the last page.

### Example Usage

<!-- UsageSnippet language="python" operationID="list_users_users_get" method="get" path="/users" example="default" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models


with SDK() as sdk:

    res = sdk.tenanted.users.list_users_users_get(security=models.ListUsersUsersGetSecurity(
        http_bearer="<YOUR_BEARER_TOKEN_HERE>",
    ), limit=50, api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                       | Type                                                                                                                            | Required                                                                                                                        | Description                                                                                                                     | Example                                                                                                                         |
| ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `security`                                                                                                                      | [models.ListUsersUsersGetSecurity](../../models/listusersusersgetsecurity.md)                                                   | :heavy_check_mark:                                                                                                              | N/A                                                                                                                             |                                                                                                                                 |
| `limit`                                                                                                                         | *Optional[int]*                                                                                                                 | :heavy_minus_sign:                                                                                                              | Maximum number of items to return.                                                                                              |                                                                                                                                 |
| `cursor`                                                                                                                        | *OptionalNullable[str]*                                                                                                         | :heavy_minus_sign:                                                                                                              | Opaque cursor from a prior response's nextCursor or previousCursor. Omit for the first page.                                    |                                                                                                                                 |
| `api_version`                                                                                                                   | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                                    | :heavy_minus_sign:                                                                                                              | N/A                                                                                                                             |                                                                                                                                 |
| `organization_id`                                                                                                               | *OptionalNullable[str]*                                                                                                         | :heavy_minus_sign:                                                                                                              | Target client organization. Omit to manage the partner firm team when the bearer is an Owner or Admin of exactly one portfolio. | orgn_12345                                                                                                                      |
| `connection_id`                                                                                                                 | *OptionalNullable[str]*                                                                                                         | :heavy_minus_sign:                                                                                                              | Target connection id; resolves to its organization.                                                                             | conn_12345                                                                                                                      |
| `entity_id`                                                                                                                     | *OptionalNullable[str]*                                                                                                         | :heavy_minus_sign:                                                                                                              | Platform entity id; resolves to a connection's organization.                                                                    | realm_12345                                                                                                                     |
| `entity_source`                                                                                                                 | *OptionalNullable[str]*                                                                                                         | :heavy_minus_sign:                                                                                                              | Optional source to disambiguate an Entity-Id.                                                                                   | QUICKBOOKS                                                                                                                      |
| `retries`                                                                                                                       | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                | :heavy_minus_sign:                                                                                                              | Configuration to override the default retry behavior of the client.                                                             |                                                                                                                                 |

### Response

**[tenanted_orguserpage.OrgUserPage](../../models/tenanted/orguserpage.md)**

### Errors

| Error Type                           | Status Code                          | Content Type                         |
| ------------------------------------ | ------------------------------------ | ------------------------------------ |
| tenanted_errorenvelope.ErrorEnvelope | 400, 401, 403, 404, 422              | application/json                     |
| tenanted_errorenvelope.ErrorEnvelope | 503                                  | application/json                     |
| errors.APIError                      | 4XX, 5XX                             | \*/\*                                |