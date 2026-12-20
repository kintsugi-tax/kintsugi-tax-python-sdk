# Tenanted.Imports

## Overview

### Available Operations

* [get_import_template_imports_template_get](#get_import_template_imports_template_get) - Download a CSV import template
* [validate_import_imports_validate_post](#validate_import_imports_validate_post) - Validate a CSV file
* [get_import_imports_import_id_get](#get_import_imports_import_id_get) - Get an import by id
* [get_import_error_file_imports_import_id_error_file_get](#get_import_error_file_imports_import_id_error_file_get) - Get a download link for an import's error artifact
* [ingest_import_imports_import_id_ingest_post](#ingest_import_imports_import_id_ingest_post) - Import the validated rows

## get_import_template_imports_template_get

Download the standard import template with the source column pre-filled.

### Example Usage

<!-- UsageSnippet language="python" operationID="get_import_template_imports_template_get" method="get" path="/imports/template" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models


with SDK() as sdk:

    sdk.tenanted.imports.get_import_template_imports_template_get(security=models.GetImportTemplateImportsTemplateGetSecurity(
        tenanted_api_key_header="<YOUR_API_KEY_HERE>",
    ), api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS")

    # Use the SDK ...

```

### Parameters

| Parameter                                                                                                              | Type                                                                                                                   | Required                                                                                                               | Description                                                                                                            | Example                                                                                                                |
| ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `security`                                                                                                             | [models.GetImportTemplateImportsTemplateGetSecurity](../../models/getimporttemplateimportstemplategetsecurity.md)      | :heavy_check_mark:                                                                                                     | N/A                                                                                                                    |                                                                                                                        |
| `source`                                                                                                               | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | Source value to embed in the template (e.g. STRIPE, PROVISION). All sources use the same standard CSV template format. |                                                                                                                        |
| `provision_template`                                                                                                   | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | For PROVISION only: cash or accrual.                                                                                   |                                                                                                                        |
| `format_`                                                                                                              | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | Download format: csv (default) or xlsx. xlsx is ProVision-only.                                                        |                                                                                                                        |
| `direction`                                                                                                            | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | SALE (default) or PURCHASE.                                                                                            |                                                                                                                        |
| `api_version`                                                                                                          | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                           | :heavy_minus_sign:                                                                                                     | N/A                                                                                                                    |                                                                                                                        |
| `organization_id`                                                                                                      | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | Target organization id (Organization-Id selector).                                                                     | orgn_12345                                                                                                             |
| `connection_id`                                                                                                        | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | Target connection id; resolves to its organization.                                                                    | conn_12345                                                                                                             |
| `entity_id`                                                                                                            | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | Platform entity id; resolves to a connection's organization.                                                           | realm_12345                                                                                                            |
| `entity_source`                                                                                                        | *OptionalNullable[str]*                                                                                                | :heavy_minus_sign:                                                                                                     | Optional source to disambiguate an Entity-Id.                                                                          | QUICKBOOKS                                                                                                             |
| `retries`                                                                                                              | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                       | :heavy_minus_sign:                                                                                                     | Configuration to override the default retry behavior of the client.                                                    |                                                                                                                        |

### Errors

| Error Type                           | Status Code                          | Content Type                         |
| ------------------------------------ | ------------------------------------ | ------------------------------------ |
| tenanted_errorenvelope.ErrorEnvelope | 400, 401, 403, 404, 422              | application/json                     |
| errors.APIError                      | 4XX, 5XX                             | \*/\*                                |

## validate_import_imports_validate_post

Check a CSV file's contents before uploading it. Always answers 200; check `isValid` and `errors` to see whether the file passed.

### Example Usage

<!-- UsageSnippet language="python" operationID="validate_import_imports_validate_post" method="post" path="/imports/validate" example="default" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models


with SDK() as sdk:

    res = sdk.tenanted.imports.validate_import_imports_validate_post(security=models.ValidateImportImportsValidatePostSecurity(
        tenanted_api_key_header="<YOUR_API_KEY_HERE>",
    ), file_name="example.file", data="<value>", source="<value>", api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                           | Type                                                                                                                                                | Required                                                                                                                                            | Description                                                                                                                                         | Example                                                                                                                                             |
| --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `security`                                                                                                                                          | [models.ValidateImportImportsValidatePostSecurity](../../models/validateimportimportsvalidatepostsecurity.md)                                       | :heavy_check_mark:                                                                                                                                  | N/A                                                                                                                                                 |                                                                                                                                                     |
| `file_name`                                                                                                                                         | *str*                                                                                                                                               | :heavy_check_mark:                                                                                                                                  | Name of the file being validated.                                                                                                                   |                                                                                                                                                     |
| `data`                                                                                                                                              | *str*                                                                                                                                               | :heavy_check_mark:                                                                                                                                  | Raw CSV file contents.                                                                                                                              |                                                                                                                                                     |
| `source`                                                                                                                                            | *str*                                                                                                                                               | :heavy_check_mark:                                                                                                                                  | Import source the file was exported for.                                                                                                            |                                                                                                                                                     |
| `api_version`                                                                                                                                       | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                                                        | :heavy_minus_sign:                                                                                                                                  | N/A                                                                                                                                                 |                                                                                                                                                     |
| `organization_id`                                                                                                                                   | *OptionalNullable[str]*                                                                                                                             | :heavy_minus_sign:                                                                                                                                  | Target organization id (Organization-Id selector).                                                                                                  | orgn_12345                                                                                                                                          |
| `connection_id`                                                                                                                                     | *OptionalNullable[str]*                                                                                                                             | :heavy_minus_sign:                                                                                                                                  | Target connection id; resolves to its organization.                                                                                                 | conn_12345                                                                                                                                          |
| `entity_id`                                                                                                                                         | *OptionalNullable[str]*                                                                                                                             | :heavy_minus_sign:                                                                                                                                  | Platform entity id; resolves to a connection's organization.                                                                                        | realm_12345                                                                                                                                         |
| `entity_source`                                                                                                                                     | *OptionalNullable[str]*                                                                                                                             | :heavy_minus_sign:                                                                                                                                  | Optional source to disambiguate an Entity-Id.                                                                                                       | QUICKBOOKS                                                                                                                                          |
| `direction`                                                                                                                                         | [OptionalNullable[tenanted_publictransactiondirectionenum.PublicTransactionDirectionEnum]](../../models/tenanted/publictransactiondirectionenum.md) | :heavy_minus_sign:                                                                                                                                  | SALE or PURCHASE for the whole file; blank per-row direction cells take this value.                                                                 |                                                                                                                                                     |
| `retries`                                                                                                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                    | :heavy_minus_sign:                                                                                                                                  | Configuration to override the default retry behavior of the client.                                                                                 |                                                                                                                                                     |

### Response

**[tenanted_importvalidationresult.ImportValidationResult](../../models/tenanted/importvalidationresult.md)**

### Errors

| Error Type                           | Status Code                          | Content Type                         |
| ------------------------------------ | ------------------------------------ | ------------------------------------ |
| tenanted_errorenvelope.ErrorEnvelope | 400, 401, 403, 404, 422              | application/json                     |
| errors.APIError                      | 4XX, 5XX                             | \*/\*                                |

## get_import_imports_import_id_get

Fetch a single import by id. Returns 404 if it does not exist or belongs to an organization your credential cannot access.

### Example Usage

<!-- UsageSnippet language="python" operationID="get_import_imports__import_id__get" method="get" path="/imports/{import_id}" example="default" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models


with SDK() as sdk:

    res = sdk.tenanted.imports.get_import_imports_import_id_get(security=models.GetImportImportsImportIDGetSecurity(
        tenanted_api_key_header="<YOUR_API_KEY_HERE>",
    ), import_id="<id>", api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                         | Type                                                                                              | Required                                                                                          | Description                                                                                       | Example                                                                                           |
| ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| `security`                                                                                        | [models.GetImportImportsImportIDGetSecurity](../../models/getimportimportsimportidgetsecurity.md) | :heavy_check_mark:                                                                                | N/A                                                                                               |                                                                                                   |
| `import_id`                                                                                       | *str*                                                                                             | :heavy_check_mark:                                                                                | The unique identifier of the import.                                                              |                                                                                                   |
| `api_version`                                                                                     | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                      | :heavy_minus_sign:                                                                                | N/A                                                                                               |                                                                                                   |
| `organization_id`                                                                                 | *OptionalNullable[str]*                                                                           | :heavy_minus_sign:                                                                                | Narrow the request to one organization (Organization-Id selector).                                | orgn_12345                                                                                        |
| `connection_id`                                                                                   | *OptionalNullable[str]*                                                                           | :heavy_minus_sign:                                                                                | Narrow the request to a connection's organization.                                                | conn_12345                                                                                        |
| `entity_id`                                                                                       | *OptionalNullable[str]*                                                                           | :heavy_minus_sign:                                                                                | Narrow the request to a platform entity's organization.                                           | realm_12345                                                                                       |
| `entity_source`                                                                                   | *OptionalNullable[str]*                                                                           | :heavy_minus_sign:                                                                                | Optional source to disambiguate an Entity-Id.                                                     | QUICKBOOKS                                                                                        |
| `retries`                                                                                         | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                  | :heavy_minus_sign:                                                                                | Configuration to override the default retry behavior of the client.                               |                                                                                                   |

### Response

**[tenanted_import_.Import](../../models/tenanted/import_.md)**

### Errors

| Error Type                           | Status Code                          | Content Type                         |
| ------------------------------------ | ------------------------------------ | ------------------------------------ |
| tenanted_errorenvelope.ErrorEnvelope | 400, 401, 403, 404, 422              | application/json                     |
| errors.APIError                      | 4XX, 5XX                             | \*/\*                                |

## get_import_error_file_imports_import_id_error_file_get

Return download instructions for the validation or import error artifact. Pass `phase=import` for row-processing errors; validation errors are the default.

### Example Usage

<!-- UsageSnippet language="python" operationID="get_import_error_file_imports__import_id__error_file_get" method="get" path="/imports/{import_id}/error-file" example="default" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models


with SDK() as sdk:

    res = sdk.tenanted.imports.get_import_error_file_imports_import_id_error_file_get(security=models.GetImportErrorFileImportsImportIDErrorFileGetSecurity(
        tenanted_api_key_header="<YOUR_API_KEY_HERE>",
    ), import_id="<id>", api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                             | Type                                                                                                                                  | Required                                                                                                                              | Description                                                                                                                           | Example                                                                                                                               |
| ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `security`                                                                                                                            | [models.GetImportErrorFileImportsImportIDErrorFileGetSecurity](../../models/getimporterrorfileimportsimportiderrorfilegetsecurity.md) | :heavy_check_mark:                                                                                                                    | N/A                                                                                                                                   |                                                                                                                                       |
| `import_id`                                                                                                                           | *str*                                                                                                                                 | :heavy_check_mark:                                                                                                                    | The unique identifier of the import.                                                                                                  |                                                                                                                                       |
| `phase`                                                                                                                               | *OptionalNullable[str]*                                                                                                               | :heavy_minus_sign:                                                                                                                    | 'validation' (default) or 'import'.                                                                                                   |                                                                                                                                       |
| `api_version`                                                                                                                         | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                                          | :heavy_minus_sign:                                                                                                                    | N/A                                                                                                                                   |                                                                                                                                       |
| `organization_id`                                                                                                                     | *OptionalNullable[str]*                                                                                                               | :heavy_minus_sign:                                                                                                                    | Narrow the request to one organization (Organization-Id selector).                                                                    | orgn_12345                                                                                                                            |
| `connection_id`                                                                                                                       | *OptionalNullable[str]*                                                                                                               | :heavy_minus_sign:                                                                                                                    | Narrow the request to a connection's organization.                                                                                    | conn_12345                                                                                                                            |
| `entity_id`                                                                                                                           | *OptionalNullable[str]*                                                                                                               | :heavy_minus_sign:                                                                                                                    | Narrow the request to a platform entity's organization.                                                                               | realm_12345                                                                                                                           |
| `entity_source`                                                                                                                       | *OptionalNullable[str]*                                                                                                               | :heavy_minus_sign:                                                                                                                    | Optional source to disambiguate an Entity-Id.                                                                                         | QUICKBOOKS                                                                                                                            |
| `retries`                                                                                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                      | :heavy_minus_sign:                                                                                                                    | Configuration to override the default retry behavior of the client.                                                                   |                                                                                                                                       |

### Response

**[tenanted_importerrorfiledownload.ImportErrorFileDownload](../../models/tenanted/importerrorfiledownload.md)**

### Errors

| Error Type                           | Status Code                          | Content Type                         |
| ------------------------------------ | ------------------------------------ | ------------------------------------ |
| tenanted_errorenvelope.ErrorEnvelope | 400, 401, 403, 404, 422              | application/json                     |
| errors.APIError                      | 4XX, 5XX                             | \*/\*                                |

## ingest_import_imports_import_id_ingest_post

Import the rows that passed validation. `submitMode` `ALL` requires every row to have passed validation; `VALID_ONLY` imports the rows that passed and skips the rest.

### Example Usage

<!-- UsageSnippet language="python" operationID="ingest_import_imports__import_id__ingest_post" method="post" path="/imports/{import_id}/ingest" example="default" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models
from kintsugi_tax_platform_sdk.models.tenanted import importingestrequest as tenanted_importingestrequest


with SDK() as sdk:

    res = sdk.tenanted.imports.ingest_import_imports_import_id_ingest_post(security=models.IngestImportImportsImportIDIngestPostSecurity(
        tenanted_api_key_header="<YOUR_API_KEY_HERE>",
    ), import_id="<id>", submit_mode=tenanted_importingestrequest.Submitmode.VALID_ONLY, idempotency_key="<value>", api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                             | Type                                                                                                                  | Required                                                                                                              | Description                                                                                                           | Example                                                                                                               |
| --------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `security`                                                                                                            | [models.IngestImportImportsImportIDIngestPostSecurity](../../models/ingestimportimportsimportidingestpostsecurity.md) | :heavy_check_mark:                                                                                                    | N/A                                                                                                                   |                                                                                                                       |
| `import_id`                                                                                                           | *str*                                                                                                                 | :heavy_check_mark:                                                                                                    | The unique identifier of the import.                                                                                  |                                                                                                                       |
| `submit_mode`                                                                                                         | [tenanted_importingestrequest.Submitmode](../../models/tenanted/submitmode.md)                                        | :heavy_check_mark:                                                                                                    | ALL requires every row to have passed validation. VALID_ONLY imports the rows that passed and skips the rest.         |                                                                                                                       |
| `idempotency_key`                                                                                                     | *str*                                                                                                                 | :heavy_check_mark:                                                                                                    | Caller-supplied key so a retried import request does not queue twice.                                                 |                                                                                                                       |
| `api_version`                                                                                                         | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                          | :heavy_minus_sign:                                                                                                    | N/A                                                                                                                   |                                                                                                                       |
| `organization_id`                                                                                                     | *OptionalNullable[str]*                                                                                               | :heavy_minus_sign:                                                                                                    | Target organization id (Organization-Id selector).                                                                    | orgn_12345                                                                                                            |
| `connection_id`                                                                                                       | *OptionalNullable[str]*                                                                                               | :heavy_minus_sign:                                                                                                    | Target connection id; resolves to its organization.                                                                   | conn_12345                                                                                                            |
| `entity_id`                                                                                                           | *OptionalNullable[str]*                                                                                               | :heavy_minus_sign:                                                                                                    | Platform entity id; resolves to a connection's organization.                                                          | realm_12345                                                                                                           |
| `entity_source`                                                                                                       | *OptionalNullable[str]*                                                                                               | :heavy_minus_sign:                                                                                                    | Optional source to disambiguate an Entity-Id.                                                                         | QUICKBOOKS                                                                                                            |
| `retries`                                                                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                      | :heavy_minus_sign:                                                                                                    | Configuration to override the default retry behavior of the client.                                                   |                                                                                                                       |

### Response

**[tenanted_importingestresult.ImportIngestResult](../../models/tenanted/importingestresult.md)**

### Errors

| Error Type                           | Status Code                          | Content Type                         |
| ------------------------------------ | ------------------------------------ | ------------------------------------ |
| tenanted_errorenvelope.ErrorEnvelope | 400, 401, 403, 404, 409, 422         | application/json                     |
| tenanted_errorenvelope.ErrorEnvelope | 503                                  | application/json                     |
| errors.APIError                      | 4XX, 5XX                             | \*/\*                                |