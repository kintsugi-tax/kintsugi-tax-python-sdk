# PublicCertificateReviewStatusEnum

Review status of a certificate uploaded against an exemption request.

## Example Usage

```python
from kintsugi_tax_platform_sdk.models.tenanted import PublicCertificateReviewStatusEnum

value = PublicCertificateReviewStatusEnum.QUEUED
```


## Values

| Name               | Value              |
| ------------------ | ------------------ |
| `QUEUED`           | QUEUED             |
| `PROCESSING`       | PROCESSING         |
| `UNSUPPORTED`      | UNSUPPORTED        |
| `SUGGESTED_REJECT` | SUGGESTED_REJECT   |
| `DUPLICATE`        | DUPLICATE          |
| `NEEDS_REVIEW`     | NEEDS_REVIEW       |
| `READY_TO_APPROVE` | READY_TO_APPROVE   |
| `APPROVED`         | APPROVED           |
| `REJECTED`         | REJECTED           |