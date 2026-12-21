# PublicExemptionTypeEnum

Scope of the exemption certificate.

``CUSTOMER`` and ``WHOLESALE`` exempt by buyer; ``TRANSACTION`` exempts a
specific sale; ``REVERSE_CHARGE`` shifts liability to the buyer under B2B
rules. ``PARTIAL`` is a customer exemption for a named certificate form
that reduces tax rather than removing it.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicExemptionTypeEnum

value = PublicExemptionTypeEnum.CUSTOMER
```


## Values

| Name             | Value            |
| ---------------- | ---------------- |
| `CUSTOMER`       | customer         |
| `WHOLESALE`      | wholesale        |
| `TRANSACTION`    | transaction      |
| `REVERSE_CHARGE` | reverse_charge   |
| `PARTIAL`        | partial          |