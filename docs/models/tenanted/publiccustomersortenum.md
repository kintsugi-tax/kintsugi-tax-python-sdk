# PublicCustomerSortEnum

Sort keys for ``GET /customers``. Defaults to ``createdAt``.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicCustomerSortEnum

value = PublicCustomerSortEnum.CREATED_AT
```


## Values

| Name          | Value         |
| ------------- | ------------- |
| `CREATED_AT`  | createdAt     |
| `NAME`        | name          |
| `STREET1`     | street1       |
| `CITY`        | city          |
| `STATE`       | state         |
| `POSTAL_CODE` | postalCode    |
| `COUNTRY`     | country       |
| `STATUS`      | status        |