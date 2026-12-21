# Exemptions

## Overview

### Available Operations

* [list](#list) - Get exemptions
* [create](#create) - Create exemption
* [list_partial_certificate_types_v1_exemptions_partial_certificate_types_get](#list_partial_certificate_types_v1_exemptions_partial_certificate_types_get) - List partial certificate types
* [get](#get) - Get exemption by id
* [list_attachments](#list_attachments) - Get attachments for exemption
* [upload_certificate](#upload_certificate) - Upload exemption certificate

## list

Retrieve a list of exemptions based on filters.

### Example Usage

<!-- UsageSnippet language="python" operationID="get_exemptions_v1_exemptions_get" method="get" path="/v1/exemptions" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.exemptions.list(x_organization_id="org_12345", search_query="John", status_in="ACTIVE,INACTIVE,EXPIRED", country_code=[
        "U",
        "S",
    ], jurisdiction="CA", start_date=date.fromisoformat("2024-01-01"), end_date=date.fromisoformat("2024-01-01"), customer_id="cust_1234", transaction_id="trans_1234", connection_id_in="conn_abc123,conn_def456", order_by="end_date,FEIN,sales_tax_id,status", page=1, size=50)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                      | Type                                                                                                                                                           | Required                                                                                                                                                       | Description                                                                                                                                                    | Example                                                                                                                                                        |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `x_organization_id`                                                                                                                                            | *Nullable[str]*                                                                                                                                                | :heavy_check_mark:                                                                                                                                             | The unique identifier for the organization making the request                                                                                                  | org_12345                                                                                                                                                      |
| `search_query`                                                                                                                                                 | *OptionalNullable[str]*                                                                                                                                        | :heavy_minus_sign:                                                                                                                                             | Search term to filter exemptions by exemption ID, customer name, or customer email                                                                             | John                                                                                                                                                           |
| `status_in`                                                                                                                                                    | *OptionalNullable[str]*                                                                                                                                        | :heavy_minus_sign:                                                                                                                                             | Filter exemptions by their status                                                                                                                              |                                                                                                                                                                |
| `country_code`                                                                                                                                                 | List[[models.GetExemptionsV1ExemptionsGetCountryCode](../../models/getexemptionsv1exemptionsgetcountrycode.md)]                                                | :heavy_minus_sign:                                                                                                                                             | Country code in ISO 3166-1 alpha-2 format                                                                                                                      | US                                                                                                                                                             |
| `jurisdiction`                                                                                                                                                 | *OptionalNullable[str]*                                                                                                                                        | :heavy_minus_sign:                                                                                                                                             | Jurisdiction identifier                                                                                                                                        | CA                                                                                                                                                             |
| `start_date`                                                                                                                                                   | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                                                                   | :heavy_minus_sign:                                                                                                                                             | Include exemptions whose validity start date is on or after this date (YYYY-MM-DD)                                                                             | 2024-01-01                                                                                                                                                     |
| `end_date`                                                                                                                                                     | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                                                                   | :heavy_minus_sign:                                                                                                                                             | Include exemptions whose validity end date is on or before this date (YYYY-MM-DD). Open-ended exemptions (null end date) are excluded when this filter is set. | 2024-01-01                                                                                                                                                     |
| `customer_id`                                                                                                                                                  | *OptionalNullable[str]*                                                                                                                                        | :heavy_minus_sign:                                                                                                                                             | Customer ID to filter exemptions                                                                                                                               | cust_1234                                                                                                                                                      |
| `transaction_id`                                                                                                                                               | *OptionalNullable[str]*                                                                                                                                        | :heavy_minus_sign:                                                                                                                                             | Transaction ID to filter exemptions                                                                                                                            | trans_1234                                                                                                                                                     |
| `connection_id_in`                                                                                                                                             | *OptionalNullable[str]*                                                                                                                                        | :heavy_minus_sign:                                                                                                                                             | Filter exemptions by customer connection ID (comma-separated)                                                                                                  | conn_abc123,conn_def456                                                                                                                                        |
| `order_by`                                                                                                                                                     | *OptionalNullable[str]*                                                                                                                                        | :heavy_minus_sign:                                                                                                                                             | Fields to sort by (comma-separated)                                                                                                                            |                                                                                                                                                                |
| `page`                                                                                                                                                         | *Optional[int]*                                                                                                                                                | :heavy_minus_sign:                                                                                                                                             | Page number                                                                                                                                                    |                                                                                                                                                                |
| `size`                                                                                                                                                         | *Optional[int]*                                                                                                                                                | :heavy_minus_sign:                                                                                                                                             | Page size                                                                                                                                                      |                                                                                                                                                                |
| `retries`                                                                                                                                                      | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                               | :heavy_minus_sign:                                                                                                                                             | Configuration to override the default retry behavior of the client.                                                                                            |                                                                                                                                                                |

### Response

**[v1_fastapi_pagination_default_page_exemptionread_2.FastapiPaginationDefaultPageExemptionRead2](../../models/v1/fastapipaginationdefaultpageexemptionread2.md)**

### Errors

| Error Type                                                                                                       | Status Code                                                                                                      | Content Type                                                                                                     |
| ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| v1_errorresponse.ErrorResponse                                                                                   | 401                                                                                                              | application/json                                                                                                 |
| v1_backend_src_exemptions_responses_validationerrorresponse.BackendSrcExemptionsResponsesValidationErrorResponse | 422                                                                                                              | application/json                                                                                                 |
| v1_errorresponse.ErrorResponse                                                                                   | 500                                                                                                              | application/json                                                                                                 |
| errors.APIError                                                                                                  | 4XX, 5XX                                                                                                         | \*/\*                                                                                                            |

## create

The Create Exemption API allows you to create a new exemption record.
    This includes defining details such as exemption type, jurisdiction,
    Country, State, validity dates, etc.

### Example Usage

<!-- UsageSnippet language="python" operationID="create_exemption_v1_exemptions_post" method="post" path="/v1/exemptions" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK
from kintsugi_tax_platform_sdk.models.v1 import countrycodeenum as v1_countrycodeenum, exemptionstatus as v1_exemptionstatus, exemptiontype as v1_exemptiontype


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.exemptions.create(x_organization_id="org_12345", exemption_type=v1_exemptiontype.ExemptionType.WHOLESALE, start_date=date.fromisoformat("2024-01-01"), customer_id="cust_001", fein="12-3456789", sales_tax_id="ST-98765", exemption_status=v1_exemptionstatus.ExemptionStatus.ACTIVE, jurisdiction="CA", country_code=v1_countrycodeenum.CountryCodeEnum.US, end_date=date.fromisoformat("2026-01-01"), transaction_id="txn_123", reseller=True)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                   | Type                                                                                                        | Required                                                                                                    | Description                                                                                                 | Example                                                                                                     |
| ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `x_organization_id`                                                                                         | *Nullable[str]*                                                                                             | :heavy_check_mark:                                                                                          | The unique identifier for the organization making the request                                               | org_12345                                                                                                   |
| `exemption_type`                                                                                            | [v1_exemptiontype.ExemptionType](../../models/v1/exemptiontype.md)                                          | :heavy_check_mark:                                                                                          | N/A                                                                                                         |                                                                                                             |
| `start_date`                                                                                                | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                | :heavy_check_mark:                                                                                          | Start date for the exemption validity period (YYYY-MM-DD format)                                            |                                                                                                             |
| `customer_id`                                                                                               | *str*                                                                                                       | :heavy_check_mark:                                                                                          | Unique identifier for the customer associated with the exemption                                            |                                                                                                             |
| `fein`                                                                                                      | *str*                                                                                                       | :heavy_check_mark:                                                                                          | Federal Employer Identification Number                                                                      |                                                                                                             |
| `sales_tax_id`                                                                                              | *str*                                                                                                       | :heavy_check_mark:                                                                                          | Sales tax ID for the exemption                                                                              |                                                                                                             |
| `exemption_status`                                                                                          | [v1_exemptionstatus.ExemptionStatus](../../models/v1/exemptionstatus.md)                                    | :heavy_check_mark:                                                                                          | N/A                                                                                                         |                                                                                                             |
| `jurisdiction`                                                                                              | *OptionalNullable[str]*                                                                                     | :heavy_minus_sign:                                                                                          | The jurisdiction identifier for the exemption                                                               |                                                                                                             |
| `country_code`                                                                                              | [OptionalNullable[v1_countrycodeenum.CountryCodeEnum]](../../models/v1/countrycodeenum.md)                  | :heavy_minus_sign:                                                                                          | Country code in ISO 3166-1 alpha-2 format (e.g., 'US')                                                      |                                                                                                             |
| `end_date`                                                                                                  | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                | :heavy_minus_sign:                                                                                          | End date for the exemption validity period (YYYY-MM-DD format)                                              |                                                                                                             |
| `transaction_id`                                                                                            | *OptionalNullable[str]*                                                                                     | :heavy_minus_sign:                                                                                          | Unique identifier for the transaction, if applicable                                                        |                                                                                                             |
| `reseller`                                                                                                  | *Optional[bool]*                                                                                            | :heavy_minus_sign:                                                                                          | Indicates whether the exemption is for a reseller                                                           |                                                                                                             |
| `certificate_type`                                                                                          | *OptionalNullable[str]*                                                                                     | :heavy_minus_sign:                                                                                          | Partial-exemption certificate form code. Required when exemption_type is partial; must be absent otherwise. |                                                                                                             |
| `retries`                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                            | :heavy_minus_sign:                                                                                          | Configuration to override the default retry behavior of the client.                                         |                                                                                                             |

### Response

**[v1_backend_src_exemptions_serializers_exemptionread.BackendSrcExemptionsSerializersExemptionRead](../../models/v1/backendsrcexemptionsserializersexemptionread.md)**

### Errors

| Error Type                                                                                                       | Status Code                                                                                                      | Content Type                                                                                                     |
| ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| v1_errorresponse.ErrorResponse                                                                                   | 401                                                                                                              | application/json                                                                                                 |
| v1_backend_src_exemptions_responses_validationerrorresponse.BackendSrcExemptionsResponsesValidationErrorResponse | 422                                                                                                              | application/json                                                                                                 |
| v1_errorresponse.ErrorResponse                                                                                   | 500                                                                                                              | application/json                                                                                                 |
| errors.APIError                                                                                                  | 4XX, 5XX                                                                                                         | \*/\*                                                                                                            |

## list_partial_certificate_types_v1_exemptions_partial_certificate_types_get

Certificate forms a partial exemption may use. Pass jurisdiction to limit the list to that state.

### Example Usage

<!-- UsageSnippet language="python" operationID="list_partial_certificate_types_v1_exemptions_partial_certificate_types_get" method="get" path="/v1/exemptions/partial-certificate-types" -->
```python
from kintsugi_tax_platform_sdk import SDK


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.exemptions.list_partial_certificate_types_v1_exemptions_partial_certificate_types_get(x_organization_id="org_12345", jurisdiction="CA")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `x_organization_id`                                                 | *Nullable[str]*                                                     | :heavy_check_mark:                                                  | The unique identifier for the organization making the request       | org_12345                                                           |
| `jurisdiction`                                                      | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | Jurisdiction code. Only forms for this jurisdiction are returned.   | CA                                                                  |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[List[v1_partialcertificatetyperead.PartialCertificateTypeRead]](../../models/.md)**

### Errors

| Error Type                                 | Status Code                                | Content Type                               |
| ------------------------------------------ | ------------------------------------------ | ------------------------------------------ |
| v1_httpvalidationerror.HTTPValidationError | 422                                        | application/json                           |
| errors.APIError                            | 4XX, 5XX                                   | \*/\*                                      |

## get

The Get Exemption By ID API retrieves a specific exemption record by
    its unique ID. This API is useful for retrieving detailed information
    about a particular exemption, including its associated
    customer, organisation id, status, etc.

### Example Usage

<!-- UsageSnippet language="python" operationID="get_exemption_by_id_v1_exemptions__exemption_id__get" method="get" path="/v1/exemptions/{exemption_id}" -->
```python
from kintsugi_tax_platform_sdk import SDK


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.exemptions.get(exemption_id="<id>", x_organization_id="org_12345")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `exemption_id`                                                      | *str*                                                               | :heavy_check_mark:                                                  | The unique identifier for the exemption being retrieved.            |                                                                     |
| `x_organization_id`                                                 | *Nullable[str]*                                                     | :heavy_check_mark:                                                  | The unique identifier for the organization making the request       | org_12345                                                           |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[v1_backend_src_exemptions_schemas_exemption_exemptionread.BackendSrcExemptionsSchemasExemptionExemptionRead](../../models/v1/backendsrcexemptionsschemasexemptionexemptionread.md)**

### Errors

| Error Type                                                                                                       | Status Code                                                                                                      | Content Type                                                                                                     |
| ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| v1_errorresponse.ErrorResponse                                                                                   | 404                                                                                                              | application/json                                                                                                 |
| v1_backend_src_exemptions_responses_validationerrorresponse.BackendSrcExemptionsResponsesValidationErrorResponse | 422                                                                                                              | application/json                                                                                                 |
| v1_errorresponse.ErrorResponse                                                                                   | 500                                                                                                              | application/json                                                                                                 |
| errors.APIError                                                                                                  | 4XX, 5XX                                                                                                         | \*/\*                                                                                                            |

## list_attachments

The Get Attachments for Exemption API retrieves all
    attachments associated with a specific exemption.
    This is used to view and manage supporting documents
    like exemption certificates uploaded for a particular exemption record.

### Example Usage

<!-- UsageSnippet language="python" operationID="get_attachments_for_exemption_v1_exemptions__exemption_id__attachments_get" method="get" path="/v1/exemptions/{exemption_id}/attachments" -->
```python
from kintsugi_tax_platform_sdk import SDK


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.exemptions.list_attachments(exemption_id="<id>", x_organization_id="org_12345")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                              | Type                                                                                   | Required                                                                               | Description                                                                            | Example                                                                                |
| -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| `exemption_id`                                                                         | *str*                                                                                  | :heavy_check_mark:                                                                     | The unique identifier for the exemption<br/>        whose attachments are being retrieved. |                                                                                        |
| `x_organization_id`                                                                    | *Nullable[str]*                                                                        | :heavy_check_mark:                                                                     | The unique identifier for the organization making the request                          | org_12345                                                                              |
| `retries`                                                                              | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                       | :heavy_minus_sign:                                                                     | Configuration to override the default retry behavior of the client.                    |                                                                                        |

### Response

**[List[v1_attachmentread.AttachmentRead]](../../models/.md)**

### Errors

| Error Type                                                                                                       | Status Code                                                                                                      | Content Type                                                                                                     |
| ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| v1_errorresponse.ErrorResponse                                                                                   | 401                                                                                                              | application/json                                                                                                 |
| v1_backend_src_exemptions_responses_validationerrorresponse.BackendSrcExemptionsResponsesValidationErrorResponse | 422                                                                                                              | application/json                                                                                                 |
| errors.APIError                                                                                                  | 4XX, 5XX                                                                                                         | \*/\*                                                                                                            |

## upload_certificate

The Upload Exemption Certificate API allows you
    to upload a file attachment (e.g., exemption certificate) for a specific exemption.
    This is primarily used to associate supporting documents with an exemption record
    to ensure compliance and facilitate verification.

### Example Usage

<!-- UsageSnippet language="python" operationID="upload_exemption_certificate_v1_exemptions__exemption_id__attachments_post" method="post" path="/v1/exemptions/{exemption_id}/attachments" -->
```python
from kintsugi_tax_platform_sdk import SDK


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.exemptions.upload_certificate(exemption_id="<id>", x_organization_id="org_12345", file={
        "file_name": "example.file",
        "content": open("example.file", "rb"),
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                | Type                                                                                                                                                                                                                                                     | Required                                                                                                                                                                                                                                                 | Description                                                                                                                                                                                                                                              | Example                                                                                                                                                                                                                                                  |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `exemption_id`                                                                                                                                                                                                                                           | *str*                                                                                                                                                                                                                                                    | :heavy_check_mark:                                                                                                                                                                                                                                       | The unique identifier for the exemption to which the attachment will be associated.                                                                                                                                                                      |                                                                                                                                                                                                                                                          |
| `x_organization_id`                                                                                                                                                                                                                                      | *Nullable[str]*                                                                                                                                                                                                                                          | :heavy_check_mark:                                                                                                                                                                                                                                       | The unique identifier for the organization making the request                                                                                                                                                                                            | org_12345                                                                                                                                                                                                                                                |
| `file`                                                                                                                                                                                                                                                   | [v1_body_upload_exemption_certificate_v1_exemptions_exemption_id_attachments_post.BodyUploadExemptionCertificateV1ExemptionsExemptionIDAttachmentsPostFile](../../models/v1/bodyuploadexemptioncertificatev1exemptionsexemptionidattachmentspostfile.md) | :heavy_check_mark:                                                                                                                                                                                                                                       | The file to be uploaded. Supported format: PDF. Max size: 10 MB.                                                                                                                                                                                         |                                                                                                                                                                                                                                                          |
| `retries`                                                                                                                                                                                                                                                | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                         | :heavy_minus_sign:                                                                                                                                                                                                                                       | Configuration to override the default retry behavior of the client.                                                                                                                                                                                      |                                                                                                                                                                                                                                                          |

### Response

**[v1_attachmentread.AttachmentRead](../../models/v1/attachmentread.md)**

### Errors

| Error Type                                                                                                       | Status Code                                                                                                      | Content Type                                                                                                     |
| ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| v1_errorresponse.ErrorResponse                                                                                   | 401                                                                                                              | application/json                                                                                                 |
| v1_backend_src_exemptions_responses_validationerrorresponse.BackendSrcExemptionsResponsesValidationErrorResponse | 422                                                                                                              | application/json                                                                                                 |
| v1_errorresponse.ErrorResponse                                                                                   | 500                                                                                                              | application/json                                                                                                 |
| errors.APIError                                                                                                  | 4XX, 5XX                                                                                                         | \*/\*                                                                                                            |