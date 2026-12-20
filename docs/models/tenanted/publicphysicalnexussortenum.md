# PublicPhysicalNexusSortEnum

Sort keys for ``GET /physical-nexus``. Omit to page in the default jurisdiction order.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicPhysicalNexusSortEnum

value = PublicPhysicalNexusSortEnum.COUNTRY_CODE
```


## Values

| Name           | Value          |
| -------------- | -------------- |
| `COUNTRY_CODE` | countryCode    |
| `STATE_CODE`   | stateCode      |
| `CATEGORY`     | category       |
| `START_DATE`   | startDate      |
| `END_DATE`     | endDate        |
| `CREATED_AT`   | createdAt      |