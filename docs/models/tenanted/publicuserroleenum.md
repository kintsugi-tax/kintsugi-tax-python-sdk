# PublicUserRoleEnum

Permission tier for an organization member.

``OWNER`` and ``ADMIN`` can manage settings and users; ``MEMBER`` has
read-focused access. Ignore unrecognized values.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicUserRoleEnum

value = PublicUserRoleEnum.OWNER
```


## Values

| Name     | Value    |
| -------- | -------- |
| `OWNER`  | OWNER    |
| `ADMIN`  | ADMIN    |
| `MEMBER` | MEMBER   |