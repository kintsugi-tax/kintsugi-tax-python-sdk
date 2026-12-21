# PublicEstimateAddressTypeEnum

Which address slot you are sending on a tax estimate.

Provide ``SHIP_TO`` for destination tax; include ``SHIP_FROM`` or
``BILL_FROM`` when origin country affects reverse charge or export
treatment.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicEstimateAddressTypeEnum

value = PublicEstimateAddressTypeEnum.BILL_TO
```


## Values

| Name        | Value       |
| ----------- | ----------- |
| `BILL_TO`   | BILL_TO     |
| `SHIP_TO`   | SHIP_TO     |
| `SHIP_FROM` | SHIP_FROM   |
| `BILL_FROM` | BILL_FROM   |