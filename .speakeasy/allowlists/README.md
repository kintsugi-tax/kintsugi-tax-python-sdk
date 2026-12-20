# Public SDK allowlists

These JSON files are copies of the developer-docs gating lists. **developer-docs
is authoritative.** Refresh them from that repo when the documented surface
changes; do not treat this directory as a separate SDK allowlist.

| File | Source of truth | Role |
| --- | --- | --- |
| `customer-endpoints.json` | `developer-docs/openapi/customer-endpoints.json` | Documented Customer API (`/v1`) operations |
| `tenanted-endpoints.json` | `developer-docs/openapi/tenanted-endpoints.json` | Documented Tenanted operations |

`scripts/check_generated_operations.py` uses these lists, plus the partner-only
rule from `developer-docs/lib/partner-surface.mjs`, to verify generated
`output.yaml`. Partner, portfolio, white-label, and internal operations stay
out of the SDK.
