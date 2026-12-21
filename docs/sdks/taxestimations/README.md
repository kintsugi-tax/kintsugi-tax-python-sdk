# Tenanted.TaxEstimations

## Overview

### Available Operations

* [create_tax_estimate_tax_estimations_post](#create_tax_estimate_tax_estimations_post) - Estimate tax on a transaction

## create_tax_estimate_tax_estimations_post

Estimate the tax due on a transaction without recording it. Nothing is stored and the estimate is not retrievable afterwards, so send the same request again to price it again.

The estimate is computed for exactly one organization: send an `Organization-Id`, `Connection-Id` or `Entity-Id` selector, which a credential owning more than one organization must do.

Each line names either an `externalProductId` you have already created or a `productCategory` and `productSubcategory` pair, which is priced without creating a product. An `externalProductId` is unique only within a connection, so when the same id exists in more than one of your connections, send a `Connection-Id` to price against that connection's product; without one an ambiguous id returns 400. Addresses are validated as part of the estimate: an address that cannot be validated returns 400, one in a country Kintsugi does not cover returns 422, and an address-validation outage returns 503.

Tax is only due where an active registration covers the destination, so `hasActiveRegistration` false comes back with every amount at zero. Set `simulateActiveRegistration` to see what the transaction would be taxed at if you were registered there.

### Example Usage: categoryPair

<!-- UsageSnippet language="python" operationID="create_tax_estimate_tax_estimations_post" method="post" path="/tax-estimations" example="categoryPair" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models
from kintsugi_tax_platform_sdk.models.tenanted import publicestimateaddresstypeenum as tenanted_publicestimateaddresstypeenum
from kintsugi_tax_platform_sdk.utils import parse_datetime


with SDK() as sdk:

    res = sdk.tenanted.tax_estimations.create_tax_estimate_tax_estimations_post(security=models.CreateTaxEstimateTaxEstimationsPostSecurity(
        tenanted_api_key_header="<YOUR_API_KEY_HERE>",
    ), external_id="txn-1001", date_=parse_datetime("2026-07-28T12:00:00Z"), currency="USD", addresses=[
        {
            "public_estimate_address_type_enum": tenanted_publicestimateaddresstypeenum.PublicEstimateAddressTypeEnum.SHIP_TO,
            "city": "Austin",
            "state": "TX",
            "postal_code": "78701",
            "country_code": "US",
        },
    ], transaction_items=[
        {
            "external_id": "item-1",
            "product_category": "Physical",
            "product_subcategory": "General Clothing",
            "quantity": "2",
            "amount": "100.00",
        },
    ], api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS", simulate_active_registration=False, customer={
        "external_id": "cust-1001",
        "country_code": "US",
    })

    # Handle response
    print(res)

```
### Example Usage: default

<!-- UsageSnippet language="python" operationID="create_tax_estimate_tax_estimations_post" method="post" path="/tax-estimations" example="default" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models
from kintsugi_tax_platform_sdk.models.tenanted import publicestimateaddresstypeenum as tenanted_publicestimateaddresstypeenum
from kintsugi_tax_platform_sdk.utils import parse_datetime


with SDK() as sdk:

    res = sdk.tenanted.tax_estimations.create_tax_estimate_tax_estimations_post(security=models.CreateTaxEstimateTaxEstimationsPostSecurity(
        tenanted_api_key_header="<YOUR_API_KEY_HERE>",
    ), external_id="txn-1001", date_=parse_datetime("2026-07-28T12:00:00Z"), currency="USD", addresses=[
        {
            "public_estimate_address_type_enum": tenanted_publicestimateaddresstypeenum.PublicEstimateAddressTypeEnum.SHIP_FROM,
            "city": "Austin",
            "state": "TX",
            "postal_code": "78701",
            "country_code": "US",
        },
    ], transaction_items=[], api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS", simulate_active_registration=False, customer={
        "external_id": "cust-1001",
        "country_code": "US",
    })

    # Handle response
    print(res)

```
### Example Usage: existingProduct

<!-- UsageSnippet language="python" operationID="create_tax_estimate_tax_estimations_post" method="post" path="/tax-estimations" example="existingProduct" -->
```python
from datetime import date
from kintsugi_tax_platform_sdk import SDK, models
from kintsugi_tax_platform_sdk.models.tenanted import publicestimateaddresstypeenum as tenanted_publicestimateaddresstypeenum
from kintsugi_tax_platform_sdk.utils import parse_datetime


with SDK() as sdk:

    res = sdk.tenanted.tax_estimations.create_tax_estimate_tax_estimations_post(security=models.CreateTaxEstimateTaxEstimationsPostSecurity(
        tenanted_api_key_header="<YOUR_API_KEY_HERE>",
    ), external_id="txn-1001", date_=parse_datetime("2026-07-28T12:00:00Z"), currency="USD", addresses=[
        {
            "public_estimate_address_type_enum": tenanted_publicestimateaddresstypeenum.PublicEstimateAddressTypeEnum.SHIP_TO,
            "city": "Austin",
            "state": "TX",
            "postal_code": "78701",
            "country_code": "US",
        },
    ], transaction_items=[
        {
            "external_id": "item-1",
            "external_product_id": "sku-1001",
            "quantity": "2",
            "amount": "100.00",
        },
    ], api_version=date.fromisoformat("2026-12-12"), organization_id="orgn_12345", connection_id="conn_12345", entity_id="realm_12345", entity_source="QUICKBOOKS", simulate_active_registration=False, customer={
        "external_id": "cust-1001",
        "country_code": "US",
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                             | Type                                                                                                                                                                                                  | Required                                                                                                                                                                                              | Description                                                                                                                                                                                           | Example                                                                                                                                                                                               |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `security`                                                                                                                                                                                            | [models.CreateTaxEstimateTaxEstimationsPostSecurity](../../models/createtaxestimatetaxestimationspostsecurity.md)                                                                                     | :heavy_check_mark:                                                                                                                                                                                    | N/A                                                                                                                                                                                                   |                                                                                                                                                                                                       |
| `external_id`                                                                                                                                                                                         | *str*                                                                                                                                                                                                 | :heavy_check_mark:                                                                                                                                                                                    | Your identifier for the transaction. Echoed on the response.                                                                                                                                          | txn-1001                                                                                                                                                                                              |
| `date_`                                                                                                                                                                                               | [date](https://docs.python.org/3/library/datetime.html#date-objects)                                                                                                                                  | :heavy_check_mark:                                                                                                                                                                                    | When the transaction takes place. Rates in force on this date are the ones applied.                                                                                                                   | 2026-07-28T12:00:00Z                                                                                                                                                                                  |
| `currency`                                                                                                                                                                                            | *str*                                                                                                                                                                                                 | :heavy_check_mark:                                                                                                                                                                                    | Currency of every amount on the request, ISO 4217. An unrecognized code returns 400.                                                                                                                  | USD                                                                                                                                                                                                   |
| `addresses`                                                                                                                                                                                           | List[[tenanted_taxestimateaddresscreate.TaxEstimateAddressCreate](../../models/tenanted/taxestimateaddresscreate.md)]                                                                                 | :heavy_check_mark:                                                                                                                                                                                    | Addresses on the transaction. Supply at least a SHIP_TO or BILL_TO; an address that cannot be validated returns 400.                                                                                  |                                                                                                                                                                                                       |
| `transaction_items`                                                                                                                                                                                   | List[[tenanted_taxestimateitemcreate.TaxEstimateItemCreate](../../models/tenanted/taxestimateitemcreate.md)]                                                                                          | :heavy_check_mark:                                                                                                                                                                                    | The lines to estimate tax for. At least one, and their amounts must sum to between -9999999999.99 and 9999999999.99.                                                                                  |                                                                                                                                                                                                       |
| `api_version`                                                                                                                                                                                         | [datetime](https://docs.python.org/3/library/datetime.html#datetime-objects)                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                                    | N/A                                                                                                                                                                                                   |                                                                                                                                                                                                       |
| `organization_id`                                                                                                                                                                                     | *OptionalNullable[str]*                                                                                                                                                                               | :heavy_minus_sign:                                                                                                                                                                                    | Target organization id (Organization-Id selector).                                                                                                                                                    | orgn_12345                                                                                                                                                                                            |
| `connection_id`                                                                                                                                                                                       | *OptionalNullable[str]*                                                                                                                                                                               | :heavy_minus_sign:                                                                                                                                                                                    | Target connection id; resolves to its organization.                                                                                                                                                   | conn_12345                                                                                                                                                                                            |
| `entity_id`                                                                                                                                                                                           | *OptionalNullable[str]*                                                                                                                                                                               | :heavy_minus_sign:                                                                                                                                                                                    | Platform entity id; resolves to a connection's organization.                                                                                                                                          | realm_12345                                                                                                                                                                                           |
| `entity_source`                                                                                                                                                                                       | *OptionalNullable[str]*                                                                                                                                                                               | :heavy_minus_sign:                                                                                                                                                                                    | Optional source to disambiguate an Entity-Id.                                                                                                                                                         | QUICKBOOKS                                                                                                                                                                                            |
| `direction`                                                                                                                                                                                           | [OptionalNullable[tenanted_publictransactiondirectionenum.PublicTransactionDirectionEnum]](../../models/tenanted/publictransactiondirectionenum.md)                                                   | :heavy_minus_sign:                                                                                                                                                                                    | Whether you are the seller (`SALE`) or the buyer (`PURCHASE`). A purchase is priced as use tax. Omit it, or send `null`, for `SALE`.                                                                  |                                                                                                                                                                                                       |
| `simulate_active_registration`                                                                                                                                                                        | *Optional[bool]*                                                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                                    | Set true to price the transaction as though you were registered in the destination jurisdiction. Use it to preview what registering would cost your buyers; leave it false to see what you owe today. |                                                                                                                                                                                                       |
| `customer`                                                                                                                                                                                            | [OptionalNullable[tenanted_taxestimatecustomer.TaxEstimateCustomer]](../../models/tenanted/taxestimatecustomer.md)                                                                                    | :heavy_minus_sign:                                                                                                                                                                                    | The buyer. `null` when you have no buyer to attribute the transaction to, in which case no customer-level exemption applies.                                                                          |                                                                                                                                                                                                       |
| `retries`                                                                                                                                                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                                    | Configuration to override the default retry behavior of the client.                                                                                                                                   |                                                                                                                                                                                                       |

### Response

**[tenanted_taxestimate.TaxEstimate](../../models/tenanted/taxestimate.md)**

### Errors

| Error Type                           | Status Code                          | Content Type                         |
| ------------------------------------ | ------------------------------------ | ------------------------------------ |
| tenanted_errorenvelope.ErrorEnvelope | 400, 401, 403, 404, 409, 422         | application/json                     |
| tenanted_errorenvelope.ErrorEnvelope | 503                                  | application/json                     |
| errors.APIError                      | 4XX, 5XX                             | \*/\*                                |