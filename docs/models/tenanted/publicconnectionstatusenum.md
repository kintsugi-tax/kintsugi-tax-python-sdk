# PublicConnectionStatusEnum

Whether an integration connection is syncing.

``CONNECTION_ERROR`` means the last sync failed and imported data may be
stale; reconnect or fix credentials before trusting it.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicConnectionStatusEnum

value = PublicConnectionStatusEnum.ACTIVE
```


## Values

| Name               | Value              |
| ------------------ | ------------------ |
| `ACTIVE`           | ACTIVE             |
| `INACTIVE`         | INACTIVE           |
| `CONNECTION_ERROR` | CONNECTION_ERROR   |