# PublicTaxLiabilitySourceEnum

Which figure backs a transaction's tax liability.

`CALCULATED` means the tax Kintsugi calculated backs the liability; `COLLECTED`
means the tax the source system reported it already collected does.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicTaxLiabilitySourceEnum

value = PublicTaxLiabilitySourceEnum.CALCULATED
```


## Values

| Name         | Value        |
| ------------ | ------------ |
| `CALCULATED` | CALCULATED   |
| `COLLECTED`  | COLLECTED    |