# PublicAddressStatusEnum

Whether an address has been validated.

An unvalidated address can resolve to the wrong jurisdiction, so this is worth
checking before treating the tax on a transaction as final.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicAddressStatusEnum

value = PublicAddressStatusEnum.UNVERIFIED
```


## Values

| Name                 | Value                |
| -------------------- | -------------------- |
| `UNVERIFIED`         | UNVERIFIED           |
| `INVALID`            | INVALID              |
| `PARTIALLY_VERIFIED` | PARTIALLY_VERIFIED   |
| `VERIFIED`           | VERIFIED             |
| `UNVERIFIABLE`       | UNVERIFIABLE         |
| `BLANK`              | BLANK                |