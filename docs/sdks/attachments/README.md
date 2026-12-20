# Tenanted.Attachments

## Overview

### Available Operations

* [list_attachments_attachments_get](#list_attachments_attachments_get) - List attachments for a related entity

## list_attachments_attachments_get

List the attachments held against one related entity, most recent first. Covers every organization your credential owns; send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector to narrow to one. `relatedEntityId` and `relatedEntityType` are both required; the type is `EXEMPTION`, `FILING`, `FILING_DOCUMENT` or `REGISTRATION`. A `REGISTRATION` listing returns every attachment stored on that registration that your organizations own, whoever uploaded it. Returns an empty list when the entity has no attachments, or is not one your credential can access.

### Example Usage

<!-- UsageSnippet language="python" operationID="list_attachments_attachments_get" method="get" path="/attachments" example="default" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models


with SDK() as sdk:

    res = sdk.tenanted.attachments.list_attachments_attachments_get(security=models.ListAttachmentsAttachmentsGetSecurity(
        tenanted_api_key_header="<YOUR_API_KEY_HERE>",
    ), related_entity_id="exmp_2mNpQr7Ls8f3k", related_entity_type="EXEMPTION", api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                             | Type                                                                                                  | Required                                                                                              | Description                                                                                           | Example                                                                                               |
| ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `security`                                                                                            | [models.ListAttachmentsAttachmentsGetSecurity](../../models/listattachmentsattachmentsgetsecurity.md) | :heavy_check_mark:                                                                                    | N/A                                                                                                   |                                                                                                       |
| `related_entity_id`                                                                                   | *str*                                                                                                 | :heavy_check_mark:                                                                                    | The related entity whose attachments to list.                                                         | exmp_2mNpQr7Ls8f3k                                                                                    |
| `related_entity_type`                                                                                 | *str*                                                                                                 | :heavy_check_mark:                                                                                    | Kind of related entity.                                                                               | EXEMPTION                                                                                             |
| `api_version`                                                                                         | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                          | :heavy_minus_sign:                                                                                    | N/A                                                                                                   |                                                                                                       |
| `organization_id`                                                                                     | *OptionalNullable[str]*                                                                               | :heavy_minus_sign:                                                                                    | Narrow the request to one organization (Organization-Id selector).                                    | orgn_12345                                                                                            |
| `connection_id`                                                                                       | *OptionalNullable[str]*                                                                               | :heavy_minus_sign:                                                                                    | Narrow the request to a connection's organization.                                                    | conn_12345                                                                                            |
| `entity_id`                                                                                           | *OptionalNullable[str]*                                                                               | :heavy_minus_sign:                                                                                    | Narrow the request to a platform entity's organization.                                               | realm_12345                                                                                           |
| `entity_source`                                                                                       | *OptionalNullable[str]*                                                                               | :heavy_minus_sign:                                                                                    | Optional source to disambiguate an Entity-Id.                                                         | QUICKBOOKS                                                                                            |
| `retries`                                                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                      | :heavy_minus_sign:                                                                                    | Configuration to override the default retry behavior of the client.                                   |                                                                                                       |

### Response

**[List[tenanted_attachment.Attachment]](../../models/.md)**

### Errors

| Error Type                           | Status Code                          | Content Type                         |
| ------------------------------------ | ------------------------------------ | ------------------------------------ |
| tenanted_errorenvelope.ErrorEnvelope | 400, 401, 403, 404, 409, 422         | application/json                     |
| errors.APIError                      | 4XX, 5XX                             | \*/\*                                |