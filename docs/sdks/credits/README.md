# Tenanted.Credits

## Overview

### Available Operations

* [list_credits_credits_get](#list_credits_credits_get) - List credits
* [create_credit_credits_post](#create_credit_credits_post) - Create a credit

## list_credits_credits_get

List credits, keyset-paginated. Covers every organization your credential owns, send an `Organization-Id`, `Connection-Id` or `Entity-Id` header to narrow to one. Filter to one registration's credits with `registrationId`. A cursor is only valid for the filters AND the organization scope it was issued under, including any selector header.

### Example Usage

<!-- UsageSnippet language="python" operationID="list_credits_credits_get" method="get" path="/credits" example="default" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models


with SDK() as sdk:

    res = sdk.tenanted.credits.list_credits_credits_get(security=models.ListCreditsCreditsGetSecurity(
        tenanted_api_key_header="<YOUR_API_KEY_HERE>",
    ), limit=50, api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                    | Type                                                                                         | Required                                                                                     | Description                                                                                  | Example                                                                                      |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `security`                                                                                   | [models.ListCreditsCreditsGetSecurity](../../models/listcreditscreditsgetsecurity.md)        | :heavy_check_mark:                                                                           | N/A                                                                                          |                                                                                              |
| `registration_id`                                                                            | *OptionalNullable[str]*                                                                      | :heavy_minus_sign:                                                                           | Return only credits held against this registration.                                          |                                                                                              |
| `limit`                                                                                      | *Optional[int]*                                                                              | :heavy_minus_sign:                                                                           | Maximum number of items to return.                                                           |                                                                                              |
| `cursor`                                                                                     | *OptionalNullable[str]*                                                                      | :heavy_minus_sign:                                                                           | Opaque cursor from a prior response's nextCursor or previousCursor. Omit for the first page. |                                                                                              |
| `api_version`                                                                                | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                 | :heavy_minus_sign:                                                                           | N/A                                                                                          |                                                                                              |
| `organization_id`                                                                            | *OptionalNullable[str]*                                                                      | :heavy_minus_sign:                                                                           | Narrow the request to one organization (Organization-Id selector).                           | orgn_12345                                                                                   |
| `connection_id`                                                                              | *OptionalNullable[str]*                                                                      | :heavy_minus_sign:                                                                           | Narrow the request to a connection's organization.                                           | conn_12345                                                                                   |
| `entity_id`                                                                                  | *OptionalNullable[str]*                                                                      | :heavy_minus_sign:                                                                           | Narrow the request to a platform entity's organization.                                      | realm_12345                                                                                  |
| `entity_source`                                                                              | *OptionalNullable[str]*                                                                      | :heavy_minus_sign:                                                                           | Optional source to disambiguate an Entity-Id.                                                | QUICKBOOKS                                                                                   |
| `retries`                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                             | :heavy_minus_sign:                                                                           | Configuration to override the default retry behavior of the client.                          |                                                                                              |

### Response

**[tenanted_creditpage.CreditPage](../../models/tenanted/creditpage.md)**

### Errors

| Error Type                           | Status Code                          | Content Type                         |
| ------------------------------------ | ------------------------------------ | ------------------------------------ |
| tenanted_errorenvelope.ErrorEnvelope | 400, 401, 403, 404, 409, 422         | application/json                     |
| errors.APIError                      | 4XX, 5XX                             | \*/\*                                |

## create_credit_credits_post

Create a credit against a registration in the given organization. `registrationId` is required and must belong to that organization. The credit `type` and `currency` are derived from the registration, an EU OSS registration produces an IVT credit in EUR (and requires `ossRegistrationCountryId`), any other supported jurisdiction produces an ITC credit in the registration country's currency. A credit for an unsupported jurisdiction is rejected.

### Example Usage

<!-- UsageSnippet language="python" operationID="create_credit_credits_post" method="post" path="/credits" example="default" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models


with SDK() as sdk:

    res = sdk.tenanted.credits.create_credit_credits_post(security=models.CreateCreditCreditsPostSecurity(
        tenanted_api_key_header="<YOUR_API_KEY_HERE>",
    ), registration_id="<id>", amount="100.00", api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS", end_date=date.fromisoformat("2026-12-31"))

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                              | Type                                                                                                                   | Required                                                                                                               | Description                                                                                                            | Example                                                                                                                |
| ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `security`                                                                                                             | [models.CreateCreditCreditsPostSecurity](../../models/createcreditcreditspostsecurity.md)                              | :heavy_check_mark:                                                                                                     | N/A                                                                                                                    |                                                                                                                        |
| `registration_id`                                                                                                      | *str*                                                                                                                  | :heavy_check_mark:                                                                                                     | The registration to hold the credit against.                                                                           |                                                                                                                        |
| `amount`                                                                                                               | *str*                                                                                                                  | :heavy_check_mark:                                                                                                     | The credit's face value, as a decimal string.                                                                          | 100.00                                                                                                                 |
| `api_version`                                                                                                          | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                           | :heavy_minus_sign:                                                                                                     | N/A                                                                                                                    |                                                                                                                        |
| `organization_id`                                                                                                      | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | Target organization id (Organization-Id selector).                                                                     | orgn_12345                                                                                                             |
| `connection_id`                                                                                                        | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | Target connection id; resolves to its organization.                                                                    | conn_12345                                                                                                             |
| `entity_id`                                                                                                            | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | Platform entity id; resolves to a connection's organization.                                                           | realm_12345                                                                                                            |
| `entity_source`                                                                                                        | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | Optional source to disambiguate an Entity-Id.                                                                          | QUICKBOOKS                                                                                                             |
| `oss_registration_country_id`                                                                                          | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | The EU OSS member-state enrollment the credit applies to. Required for an EU OSS registration; leave `null` otherwise. |                                                                                                                        |
| `end_date`                                                                                                             | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                           | :heavy_minus_sign:                                                                                                     | Date the credit expires, as YYYY-MM-DD. `null` for a credit that does not expire.                                      | 2026-12-31                                                                                                             |
| `comment`                                                                                                              | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | An optional free-text note stored with the credit.                                                                     |                                                                                                                        |
| `retries`                                                                                                              | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                       | :heavy_minus_sign:                                                                                                     | Configuration to override the default retry behavior of the client.                                                    |                                                                                                                        |

### Response

**[tenanted_credit.Credit](../../models/tenanted/credit.md)**

### Errors

| Error Type                           | Status Code                          | Content Type                         |
| ------------------------------------ | ------------------------------------ | ------------------------------------ |
| tenanted_errorenvelope.ErrorEnvelope | 400, 401, 403, 404, 409, 422         | application/json                     |
| errors.APIError                      | 4XX, 5XX                             | \*/\*                                |