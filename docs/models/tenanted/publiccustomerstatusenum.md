# PublicCustomerStatusEnum

Whether the customer record is in use or retired.

``ARCHIVED`` customers are excluded from active workflows; filter or branch
on this when syncing customer lists.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicCustomerStatusEnum

value = PublicCustomerStatusEnum.ACTIVE
```


## Values

| Name       | Value      |
| ---------- | ---------- |
| `ACTIVE`   | ACTIVE     |
| `ARCHIVED` | ARCHIVED   |