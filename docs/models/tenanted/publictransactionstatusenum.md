# PublicTransactionStatusEnum

Settlement state of the transaction.

Only ``COMMITTED`` rows count toward filed liability. ``PENDING`` may still
change; refund and cancelled states net against the original sale.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicTransactionStatusEnum

value = PublicTransactionStatusEnum.PENDING
```


## Values

| Name                 | Value                |
| -------------------- | -------------------- |
| `PENDING`            | PENDING              |
| `COMMITTED`          | COMMITTED            |
| `CANCELLED`          | CANCELLED            |
| `FULLY_REFUNDED`     | FULLY_REFUNDED       |
| `PARTIALLY_REFUNDED` | PARTIALLY_REFUNDED   |
| `INVALID`            | INVALID              |