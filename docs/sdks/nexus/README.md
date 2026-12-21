# Nexus

## Overview

### Available Operations

* [get_all](#get_all) - Get nexus for org
* [get_physical](#get_physical) - Get physical nexus
* [create_physical](#create_physical) - Create physical nexus
* [get_physical_nexus_categories_v1_nexus_physical_nexus_categories_get](#get_physical_nexus_categories_v1_nexus_physical_nexus_categories_get) - Get physical nexus categories
* [delete_physical_nexus](#delete_physical_nexus) - Delete physical nexus
* [update_physical_nexus](#update_physical_nexus) - Update physical nexus
* [get_nexus_details_for_id_v1_nexus_nexus_id_get](#get_nexus_details_for_id_v1_nexus_nexus_id_get) - Get nexus details for id

## get_all

Get a list of all nexuses for the organization.

### Example Usage

<!-- UsageSnippet language="python" operationID="get_nexus_for_org_v1_nexus_get" method="get" path="/v1/nexus" -->
```python
from kintsugi_tax_platform_sdk import SDK


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.nexus.get_all(x_organization_id="org_12345", without_pagination=False, status_in="APPROACHING,NOT_EXPOSED,PENDING_REGISTRATION,EXPOSED,APPROACHING,REGISTERED", order_by="state_code,country_code", page=1, size=50)

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `x_organization_id`                                                 | *Nullable[str]*                                                     | :heavy_check_mark:                                                  | The unique identifier for the organization making the request       | org_12345                                                           |
| `without_pagination`                                                | *Optional[bool]*                                                    | :heavy_minus_sign:                                                  | Return all results without pagination                               |                                                                     |
| `disregard_view`                                                    | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | Filter nexuses by disregard view: 'exposed' or 'disregarded'        |                                                                     |
| `search_query`                                                      | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | Search nexuses by state code or state name                          |                                                                     |
| `status_in`                                                         | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `state_code`                                                        | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `state_code_in`                                                     | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `country_code_in`                                                   | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `tax_type_in`                                                       | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `order_by`                                                          | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `collected_tax_nexus_met`                                           | *OptionalNullable[bool]*                                            | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `page`                                                              | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `size`                                                              | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[models.ResponseGetNexusForOrgV1NexusGet](../../models/responsegetnexusfororgv1nexusget.md)**

### Errors

| Error Type                                 | Status Code                                | Content Type                               |
| ------------------------------------------ | ------------------------------------------ | ------------------------------------------ |
| v1_httpvalidationerror.HTTPValidationError | 422                                        | application/json                           |
| errors.APIError                            | 4XX, 5XX                                   | \*/\*                                      |

## get_physical

Retrieve a paginated list of
    physical nexuses for a specific organization.

### Example Usage

<!-- UsageSnippet language="python" operationID="get_physical_nexus_v1_nexus_physical_nexus_get" method="get" path="/v1/nexus/physical_nexus" -->
```python
from kintsugi_tax_platform_sdk import SDK


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.nexus.get_physical(x_organization_id="org_12345", page=1, size=50, order_by="country_code,state_code,start_date,end_date")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `x_organization_id`                                                 | *Nullable[str]*                                                     | :heavy_check_mark:                                                  | The unique identifier for the organization making the request       | org_12345                                                           |
| `page`                                                              | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Page number                                                         |                                                                     |
| `size`                                                              | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Page size                                                           |                                                                     |
| `country_code`                                                      | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `state_code`                                                        | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `order_by`                                                          | *OptionalNullable[str]*                                             | :heavy_minus_sign:                                                  | N/A                                                                 |                                                                     |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[v1_page_physicalnexusread_.PagePhysicalNexusRead](../../models/v1/pagephysicalnexusread.md)**

### Errors

| Error Type                                                                                             | Status Code                                                                                            | Content Type                                                                                           |
| ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| v1_errorresponse.ErrorResponse                                                                         | 401, 404                                                                                               | application/json                                                                                       |
| v1_backend_src_nexus_responses_validationerrorresponse.BackendSrcNexusResponsesValidationErrorResponse | 422                                                                                                    | application/json                                                                                       |
| v1_errorresponse.ErrorResponse                                                                         | 500                                                                                                    | application/json                                                                                       |
| errors.APIError                                                                                        | 4XX, 5XX                                                                                               | \*/\*                                                                                                  |

## create_physical

The Create Physical Nexus API allows you to create a new physical
    nexus by specifying its attributes, including the location,
    start date, end date, etc.

### Example Usage

<!-- UsageSnippet language="python" operationID="create_physical_nexus_v1_nexus_physical_nexus_post" method="post" path="/v1/nexus/physical_nexus" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK
from kintsugi_tax_platform_sdk.models.v1 import countrycodeenum as v1_countrycodeenum, physicalnexuscategory as v1_physicalnexuscategory, physicalnexussource as v1_physicalnexussource


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.nexus.create_physical(x_organization_id="org_12345", country_code_enum=v1_countrycodeenum.CountryCodeEnum.US, state_code="CA", start_date=date.fromisoformat("2024-01-01"), physical_nexus_category=v1_physicalnexuscategory.PhysicalNexusCategory.PHYSICAL_BUSINESS_LOCATION, end_date=date.fromisoformat("2025-01-01"), external_id="ext_ABC123", physical_nexus_source=v1_physicalnexussource.PhysicalNexusSource.USER, street_1="123 Main Street", street_2="Suite 100", city="San Francisco", postal_code="94102")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                      | Type                                                                                           | Required                                                                                       | Description                                                                                    | Example                                                                                        |
| ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| `x_organization_id`                                                                            | *Nullable[str]*                                                                                | :heavy_check_mark:                                                                             | The unique identifier for the organization making the request                                  | org_12345                                                                                      |
| `country_code_enum`                                                                            | [v1_countrycodeenum.CountryCodeEnum](../../models/v1/countrycodeenum.md)                       | :heavy_check_mark:                                                                             | N/A                                                                                            |                                                                                                |
| `state_code`                                                                                   | *str*                                                                                          | :heavy_check_mark:                                                                             | The state or province code in<br/>                            ISO 3166-2 format (e.g., CA).    |                                                                                                |
| `start_date`                                                                                   | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                   | :heavy_check_mark:                                                                             | The date when the nexus became<br/>                            effective (YYYY-MM-DD).         |                                                                                                |
| `physical_nexus_category`                                                                      | [v1_physicalnexuscategory.PhysicalNexusCategory](../../models/v1/physicalnexuscategory.md)     | :heavy_check_mark:                                                                             | N/A                                                                                            |                                                                                                |
| `end_date`                                                                                     | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                   | :heavy_minus_sign:                                                                             | The date when the<br/>                                        nexus ended, if applicable.      |                                                                                                |
| `external_id`                                                                                  | *OptionalNullable[str]*                                                                        | :heavy_minus_sign:                                                                             | Optional<br/>                                        external identifier for the nexus.        |                                                                                                |
| `physical_nexus_source`                                                                        | [Optional[v1_physicalnexussource.PhysicalNexusSource]](../../models/v1/physicalnexussource.md) | :heavy_minus_sign:                                                                             | N/A                                                                                            |                                                                                                |
| `street_1`                                                                                     | *OptionalNullable[str]*                                                                        | :heavy_minus_sign:                                                                             | Primary street address for the physical presence location.                                     |                                                                                                |
| `street_2`                                                                                     | *OptionalNullable[str]*                                                                        | :heavy_minus_sign:                                                                             | Additional street address details, such as suite or unit number.                               |                                                                                                |
| `city`                                                                                         | *OptionalNullable[str]*                                                                        | :heavy_minus_sign:                                                                             | City of the physical presence location.                                                        |                                                                                                |
| `postal_code`                                                                                  | *OptionalNullable[str]*                                                                        | :heavy_minus_sign:                                                                             | ZIP or postal code of the physical presence location.                                          |                                                                                                |
| `retries`                                                                                      | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                               | :heavy_minus_sign:                                                                             | Configuration to override the default retry behavior of the client.                            |                                                                                                |

### Response

**[v1_physicalnexusread.PhysicalNexusRead](../../models/v1/physicalnexusread.md)**

### Errors

| Error Type                                                                                             | Status Code                                                                                            | Content Type                                                                                           |
| ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| v1_errorresponse.ErrorResponse                                                                         | 401                                                                                                    | application/json                                                                                       |
| v1_backend_src_nexus_responses_validationerrorresponse.BackendSrcNexusResponsesValidationErrorResponse | 422                                                                                                    | application/json                                                                                       |
| v1_errorresponse.ErrorResponse                                                                         | 500                                                                                                    | application/json                                                                                       |
| errors.APIError                                                                                        | 4XX, 5XX                                                                                               | \*/\*                                                                                                  |

## get_physical_nexus_categories_v1_nexus_physical_nexus_categories_get

Get physical nexus categories

### Example Usage

<!-- UsageSnippet language="python" operationID="get_physical_nexus_categories_v1_nexus_physical_nexus_categories_get" method="get" path="/v1/nexus/physical_nexus/categories" -->
```python
from kintsugi_tax_platform_sdk import SDK


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.nexus.get_physical_nexus_categories_v1_nexus_physical_nexus_categories_get(x_organization_id="org_12345")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                  | Type                                                                                       | Required                                                                                   | Description                                                                                | Example                                                                                    |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| `x_organization_id`                                                                        | *Nullable[str]*                                                                            | :heavy_check_mark:                                                                         | The unique identifier for the organization making the request                              | org_12345                                                                                  |
| `country_code`                                                                             | [OptionalNullable[v1_countrycodeenum.CountryCodeEnum]](../../models/v1/countrycodeenum.md) | :heavy_minus_sign:                                                                         | N/A                                                                                        |                                                                                            |
| `state_code`                                                                               | *OptionalNullable[str]*                                                                    | :heavy_minus_sign:                                                                         | N/A                                                                                        |                                                                                            |
| `retries`                                                                                  | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                           | :heavy_minus_sign:                                                                         | Configuration to override the default retry behavior of the client.                        |                                                                                            |

### Response

**[List[v1_physicalnexuscategories.PhysicalNexusCategories]](../../models/.md)**

### Errors

| Error Type                                 | Status Code                                | Content Type                               |
| ------------------------------------------ | ------------------------------------------ | ------------------------------------------ |
| v1_httpvalidationerror.HTTPValidationError | 422                                        | application/json                           |
| errors.APIError                            | 4XX, 5XX                                   | \*/\*                                      |

## delete_physical_nexus

The Delete Physical Nexus API allows you to remove an existing
    physical nexus by its unique ID.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete_physical_nexus_v1_nexus_physical_nexus__physical_nexus_id__delete" method="delete" path="/v1/nexus/physical_nexus/{physical_nexus_id}" -->
```python
from kintsugi_tax_platform_sdk import SDK


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.nexus.delete_physical_nexus(physical_nexus_id="<id>", x_organization_id="org_12345")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                              | Type                                                                                   | Required                                                                               | Description                                                                            | Example                                                                                |
| -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| `physical_nexus_id`                                                                    | *str*                                                                                  | :heavy_check_mark:                                                                     | The unique identifier of the physical<br/>                                nexus to delete. |                                                                                        |
| `x_organization_id`                                                                    | *Nullable[str]*                                                                        | :heavy_check_mark:                                                                     | The unique identifier for the organization making the request                          | org_12345                                                                              |
| `retries`                                                                              | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                       | :heavy_minus_sign:                                                                     | Configuration to override the default retry behavior of the client.                    |                                                                                        |

### Response

**[Any](../../models/.md)**

### Errors

| Error Type                                                                                             | Status Code                                                                                            | Content Type                                                                                           |
| ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| v1_errorresponse.ErrorResponse                                                                         | 401, 404                                                                                               | application/json                                                                                       |
| v1_backend_src_nexus_responses_validationerrorresponse.BackendSrcNexusResponsesValidationErrorResponse | 422                                                                                                    | application/json                                                                                       |
| v1_errorresponse.ErrorResponse                                                                         | 500                                                                                                    | application/json                                                                                       |
| errors.APIError                                                                                        | 4XX, 5XX                                                                                               | \*/\*                                                                                                  |

## update_physical_nexus

The Update Physical Nexus API allows you to modify the details of
    an existing physical nexus by its unique ID.

### Example Usage

<!-- UsageSnippet language="python" operationID="update_physical_nexus_v1_nexus_physical_nexus__physical_nexus_id__put" method="put" path="/v1/nexus/physical_nexus/{physical_nexus_id}" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK
from kintsugi_tax_platform_sdk.models.v1 import physicalnexuscategory as v1_physicalnexuscategory


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.nexus.update_physical_nexus(physical_nexus_id="<id>", x_organization_id="org_12345", start_date=date.fromisoformat("2024-01-01"), physical_nexus_category=v1_physicalnexuscategory.PhysicalNexusCategory.PHYSICAL_BUSINESS_LOCATION, end_date=date.fromisoformat("2025-01-01"), street_1="123 Main Street", street_2="Suite 100", city="San Francisco", postal_code="94102")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                         | Type                                                                                              | Required                                                                                          | Description                                                                                       | Example                                                                                           |
| ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| `physical_nexus_id`                                                                               | *str*                                                                                             | :heavy_check_mark:                                                                                | The unique identifier of the physical<br/>                                nexus to update.        |                                                                                                   |
| `x_organization_id`                                                                               | *Nullable[str]*                                                                                   | :heavy_check_mark:                                                                                | The unique identifier for the organization making the request                                     | org_12345                                                                                         |
| `start_date`                                                                                      | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                      | :heavy_check_mark:                                                                                | The date when the nexus became<br/>                                effective (YYYY-MM-DD).        |                                                                                                   |
| `physical_nexus_category`                                                                         | [v1_physicalnexuscategory.PhysicalNexusCategory](../../models/v1/physicalnexuscategory.md)        | :heavy_check_mark:                                                                                | N/A                                                                                               |                                                                                                   |
| `end_date`                                                                                        | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                      | :heavy_minus_sign:                                                                                | The date when the<br/>                                        nexus ends, if applicable (YYYY-MM-DD). |                                                                                                   |
| `street_1`                                                                                        | *OptionalNullable[str]*                                                                           | :heavy_minus_sign:                                                                                | Primary street address for the physical presence location.                                        |                                                                                                   |
| `street_2`                                                                                        | *OptionalNullable[str]*                                                                           | :heavy_minus_sign:                                                                                | Additional street address details, such as suite or unit number.                                  |                                                                                                   |
| `city`                                                                                            | *OptionalNullable[str]*                                                                           | :heavy_minus_sign:                                                                                | City of the physical presence location.                                                           |                                                                                                   |
| `postal_code`                                                                                     | *OptionalNullable[str]*                                                                           | :heavy_minus_sign:                                                                                | ZIP or postal code of the physical presence location.                                             |                                                                                                   |
| `retries`                                                                                         | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                  | :heavy_minus_sign:                                                                                | Configuration to override the default retry behavior of the client.                               |                                                                                                   |

### Response

**[v1_physicalnexusread.PhysicalNexusRead](../../models/v1/physicalnexusread.md)**

### Errors

| Error Type                                                                                             | Status Code                                                                                            | Content Type                                                                                           |
| ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| v1_errorresponse.ErrorResponse                                                                         | 401, 404                                                                                               | application/json                                                                                       |
| v1_backend_src_nexus_responses_validationerrorresponse.BackendSrcNexusResponsesValidationErrorResponse | 422                                                                                                    | application/json                                                                                       |
| v1_errorresponse.ErrorResponse                                                                         | 500                                                                                                    | application/json                                                                                       |
| errors.APIError                                                                                        | 4XX, 5XX                                                                                               | \*/\*                                                                                                  |

## get_nexus_details_for_id_v1_nexus_nexus_id_get

Get details for a specific nexus by its ID.

### Example Usage

<!-- UsageSnippet language="python" operationID="get_nexus_details_for_id_v1_nexus__nexus_id__get" method="get" path="/v1/nexus/{nexus_id}" -->
```python
from kintsugi_tax_platform_sdk import SDK


with SDK(
    api_key_header="<YOUR_API_KEY_HERE>",
) as sdk:

    res = sdk.nexus.get_nexus_details_for_id_v1_nexus_nexus_id_get(nexus_id="<id>", x_organization_id="org_12345")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         | Example                                                             |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `nexus_id`                                                          | *str*                                                               | :heavy_check_mark:                                                  | The unique identifier of the nexus.                                 |                                                                     |
| `x_organization_id`                                                 | *Nullable[str]*                                                     | :heavy_check_mark:                                                  | The unique identifier for the organization making the request       | org_12345                                                           |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |                                                                     |

### Response

**[v1_nexusresponse.NexusResponse](../../models/v1/nexusresponse.md)**

### Errors

| Error Type                                 | Status Code                                | Content Type                               |
| ------------------------------------------ | ------------------------------------------ | ------------------------------------------ |
| v1_httpvalidationerror.HTTPValidationError | 422                                        | application/json                           |
| errors.APIError                            | 4XX, 5XX                                   | \*/\*                                      |