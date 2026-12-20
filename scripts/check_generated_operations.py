#!/usr/bin/env python3
"""Verify generated output.yaml matches the developer-docs public SDK surface.

developer-docs is authoritative:
  - openapi/customer-endpoints.json
  - openapi/tenanted-endpoints.json
  - lib/partner-surface.mjs

Vendored copies of the allowlists live in .speakeasy/allowlists/. The partner
rule below is a faithful port of partner-surface.mjs so CI does not need Node.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable

try:
    import yaml
except ImportError as exc:  # pragma: no cover - CI installs PyYAML
    raise SystemExit("PyYAML is required: pip install pyyaml") from exc

HTTP_METHODS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}

# Port of developer-docs/lib/partner-surface.mjs. Keep in lockstep with that file.
_PARTNER_TERM = re.compile(r"(?:^|-)(?:portfolios?|resellers?|partners?|white-labels?)(?:-|$)")


def normalize_partner_name(name: str) -> str:
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", str(name))
    text = text.lower().replace("whitelabel", "white-label")
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return re.sub(r"^-|-$", "", text)


def names_partner_concept(name: str) -> bool:
    return bool(_PARTNER_TERM.search(normalize_partner_name(name)))


def is_partner_surface(path: str, tags: Iterable[str] | None = None) -> bool:
    tags = tags or []
    if any(names_partner_concept(tag) for tag in tags):
        return True
    return any(segment and names_partner_concept(segment) for segment in path.split("/"))


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_allowlist(path: Path) -> set[tuple[str, str]]:
    entries = json.loads(path.read_text())
    ops: set[tuple[str, str]] = set()
    for entry in entries:
        ops.add((entry["method"].lower(), entry["path"]))
    return ops


class _OpenAPILoader(yaml.SafeLoader):
    """Keep date-like OpenAPI examples as strings, including invalid dates."""


_OpenAPILoader.yaml_implicit_resolvers = {
    key: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def load_spec(path: Path) -> dict[str, Any]:
    text = path.read_text()
    if path.suffix.lower() in {".yaml", ".yml"}:
        loaded = yaml.load(text, Loader=_OpenAPILoader)
    else:
        loaded = json.loads(text)
    if not isinstance(loaded, dict):
        raise SystemExit(f"{path} is not an OpenAPI object")
    return loaded


def spec_operations(spec: dict[str, Any]) -> dict[tuple[str, str], dict[str, Any]]:
    ops: dict[tuple[str, str], dict[str, Any]] = {}
    for path, item in (spec.get("paths") or {}).items():
        if not isinstance(item, dict):
            continue
        for method, operation in item.items():
            if method.lower() not in HTTP_METHODS or not isinstance(operation, dict):
                continue
            ops[(method.lower(), path)] = operation
    return ops


def workflow_includes_tenanted(workflow_path: Path) -> bool:
    if not workflow_path.exists():
        return False
    text = workflow_path.read_text()
    return (
        "tenanted/openapi.json" in text
        or "modelNamespace: tenanted" in text
        or bool(re.search(r"docs\.trykintsugi\.com/reference/tenanted-\d{4}-\d{2}-\d{2}\.json", text))
    )


def public_tenanted_allowlist(
    tenanted_allowlist: set[tuple[str, str]],
    generated: dict[tuple[str, str], dict[str, Any]],
) -> set[tuple[str, str]]:
    public: set[tuple[str, str]] = set()
    for method, path in tenanted_allowlist:
        operation = generated.get((method, path), {})
        tags = operation.get("tags") or []
        if is_partner_surface(path, tags):
            continue
        public.add((method, path))
    return public


def check_generated_operations(
    spec_path: Path,
    customer_allowlist_path: Path,
    tenanted_allowlist_path: Path,
    require_tenanted: bool,
) -> list[str]:
    spec = load_spec(spec_path)
    generated = spec_operations(spec)
    customer = load_allowlist(customer_allowlist_path)
    tenanted = load_allowlist(tenanted_allowlist_path)
    public_tenanted = public_tenanted_allowlist(tenanted, generated)
    allowed = customer | public_tenanted

    errors: list[str] = []

    extras = sorted(generated.keys() - allowed)
    for method, path in extras:
        operation = generated[(method, path)]
        tags = operation.get("tags") or []
        if is_partner_surface(path, tags):
            errors.append(f"partner-only operation present: {method.upper()} {path}")
        else:
            errors.append(f"undocumented operation present: {method.upper()} {path}")

    missing_customer = sorted(customer - generated.keys())
    for method, path in missing_customer:
        errors.append(f"documented customer operation missing: {method.upper()} {path}")

    tenanted_present = any(not path.startswith("/v1/") for _, path in generated)
    if require_tenanted or tenanted_present:
        missing_tenanted = sorted(public_tenanted - generated.keys())
        for method, path in missing_tenanted:
            errors.append(f"documented tenanted operation missing: {method.upper()} {path}")
        if require_tenanted and not tenanted_present:
            errors.append("Tenanted input is configured but output.yaml has no Tenanted operations")

    return errors


def main(argv: list[str] | None = None) -> int:
    root = repo_root()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, default=root / "output.yaml")
    parser.add_argument(
        "--customer-allowlist",
        type=Path,
        default=root / ".speakeasy" / "allowlists" / "customer-endpoints.json",
    )
    parser.add_argument(
        "--tenanted-allowlist",
        type=Path,
        default=root / ".speakeasy" / "allowlists" / "tenanted-endpoints.json",
    )
    parser.add_argument(
        "--workflow",
        type=Path,
        default=root / ".speakeasy" / "workflow.yaml",
    )
    parser.add_argument(
        "--require-tenanted",
        action="store_true",
        help="Require the public Tenanted operations even if auto-detection is off",
    )
    args = parser.parse_args(argv)

    require_tenanted = args.require_tenanted or workflow_includes_tenanted(args.workflow)
    errors = check_generated_operations(
        spec_path=args.spec,
        customer_allowlist_path=args.customer_allowlist,
        tenanted_allowlist_path=args.tenanted_allowlist,
        require_tenanted=require_tenanted,
    )
    generated = spec_operations(load_spec(args.spec))
    v1_count = sum(1 for _, path in generated if path.startswith("/v1/"))
    tenanted_count = len(generated) - v1_count
    print(
        f"{args.spec}: {len(generated)} operations "
        f"({v1_count} customer /v1, {tenanted_count} tenanted)"
    )
    if errors:
        print(f"{len(errors)} gating failure(s):", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print("generated operations match the developer-docs public surface")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
