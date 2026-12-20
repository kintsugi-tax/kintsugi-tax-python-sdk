# PublicExemptionStatusEnum

Whether an exemption currently removes tax on matching sales.

Only ``ACTIVE`` applies at calculation time. ``EXPIRED`` and ``DEACTIVATED``
are historical; ``ARCHIVED`` records are not returned by list or by-id reads.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicExemptionStatusEnum

value = PublicExemptionStatusEnum.ACTIVE
```


## Values

| Name          | Value         |
| ------------- | ------------- |
| `ACTIVE`      | ACTIVE        |
| `INACTIVE`    | INACTIVE      |
| `EXPIRED`     | EXPIRED       |
| `DEACTIVATED` | DEACTIVATED   |
| `ARCHIVED`    | ARCHIVED      |