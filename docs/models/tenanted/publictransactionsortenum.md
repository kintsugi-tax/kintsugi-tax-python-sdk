# PublicTransactionSortEnum

Sort keys for ``GET /transactions``. Defaults to ``date`` (newest first).

``totalAmount`` sorts numerically; ``status`` and ``country`` are categorical.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicTransactionSortEnum

value = PublicTransactionSortEnum.DATE
```


## Values

| Name           | Value          |
| -------------- | -------------- |
| `DATE`         | date           |
| `TOTAL_AMOUNT` | totalAmount    |
| `STATUS`       | status         |
| `COUNTRY`      | country        |