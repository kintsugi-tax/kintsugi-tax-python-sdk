# PublicOrganizationStatusEnum

Whether the organization is available in your credential scope.

Listed orgs are ``ACTIVE``; ``ARCHIVED`` orgs are hidden from lists. By id, an
``ARCHIVED`` org returns 404, except to a signed-in user who is a direct member
of it. Ignore unrecognized values.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicOrganizationStatusEnum

value = PublicOrganizationStatusEnum.ACTIVE
```


## Values

| Name       | Value      |
| ---------- | ---------- |
| `ACTIVE`   | ACTIVE     |
| `ARCHIVED` | ARCHIVED   |