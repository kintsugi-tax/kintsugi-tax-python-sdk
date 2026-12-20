#!/usr/bin/env python3
"""Unit tests for scripts/check_generated_operations.py."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

sys_path_root = Path(__file__).resolve().parents[1]
if str(sys_path_root) not in __import__("sys").path:
    __import__("sys").path.insert(0, str(sys_path_root))

from scripts.check_generated_operations import (  # noqa: E402
    check_generated_operations,
    is_partner_surface,
    names_partner_concept,
)

ROOT = Path(__file__).resolve().parents[1]
CUSTOMER = ROOT / ".speakeasy" / "allowlists" / "customer-endpoints.json"
TENANTED = ROOT / ".speakeasy" / "allowlists" / "tenanted-endpoints.json"


def write_spec(path: Path, operations: list[tuple[str, str, list[str] | None]]) -> None:
    paths: dict = {}
    for method, op_path, tags in operations:
        paths.setdefault(op_path, {})[method] = {"tags": tags or [], "responses": {"200": {"description": "ok"}}}
    payload = {"openapi": "3.1.0", "info": {"title": "fixture", "version": "0"}, "paths": paths}
    path.write_text(json.dumps(payload))


class PartnerSurfaceTests(unittest.TestCase):
    def test_partner_spellings(self) -> None:
        for path, tags in [
            ("/portfolio/summary", []),
            ("/portfolio-resellers/portfolios", []),
            ("/v2/partner/summary", []),
            ("/public/white-label-hosts/{host}", ["White-Label Hosts (Public)"]),
            ("/whitelabel/consoles", []),
            ("/things", ["WhiteLabel"]),
            ("/things", ["white_label"]),
            ("/things", ["Portfolio Reseller"]),
            ("/things", ["Reseller Payouts"]),
            ("/partners/{partner_id}", []),
        ]:
            self.assertTrue(is_partner_surface(path, tags), f"{path} {tags}")

    def test_shared_endpoints_stay_public(self) -> None:
        for path, tags in [
            ("/organizations", ["Organizations"]),
            ("/users/{user_id}", ["Users"]),
            ("/addresses/approve", ["Addresses"]),
            ("/connections", ["Connections"]),
            ("/partnership-terms", []),
            ("/transactions", ["Transactions"]),
        ]:
            self.assertFalse(is_partner_surface(path, tags), f"{path} {tags}")
        self.assertTrue(names_partner_concept("{partner_id}"))
        self.assertFalse(names_partner_concept("Partnerships"))


class GeneratedOperationsCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        self.customer_ops = [
            (entry["method"], entry["path"], ["Customers"])
            for entry in json.loads(CUSTOMER.read_text())
        ]
        self.tenanted_ops = [
            (entry["method"], entry["path"], ["Products"])
            for entry in json.loads(TENANTED.read_text())
        ]

    def test_customer_only_fixture_fails_when_tenanted_required(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "customer-only.json"
            write_spec(spec, self.customer_ops)
            errors = check_generated_operations(
                spec_path=spec,
                customer_allowlist_path=CUSTOMER,
                tenanted_allowlist_path=TENANTED,
                require_tenanted=True,
            )
            self.assertTrue(any("tenanted" in error.lower() for error in errors))

    def test_customer_only_fixture_passes_without_tenanted_requirement(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "customer-only.json"
            write_spec(spec, self.customer_ops)
            errors = check_generated_operations(
                spec_path=spec,
                customer_allowlist_path=CUSTOMER,
                tenanted_allowlist_path=TENANTED,
                require_tenanted=False,
            )
            self.assertEqual(errors, [])

    def test_union_fixture_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "ok.json"
            write_spec(spec, self.customer_ops + self.tenanted_ops)
            errors = check_generated_operations(
                spec_path=spec,
                customer_allowlist_path=CUSTOMER,
                tenanted_allowlist_path=TENANTED,
                require_tenanted=True,
            )
            self.assertEqual(errors, [])

    def test_extra_operation_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "extra.json"
            write_spec(spec, self.customer_ops + self.tenanted_ops + [("get", "/internal/secret", ["Internal"])])
            errors = check_generated_operations(
                spec_path=spec,
                customer_allowlist_path=CUSTOMER,
                tenanted_allowlist_path=TENANTED,
                require_tenanted=True,
            )
            self.assertTrue(any("undocumented operation present: GET /internal/secret" in error for error in errors))

    def test_partner_operation_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "partner.json"
            write_spec(
                spec,
                self.customer_ops + self.tenanted_ops + [("get", "/portfolio/summary", ["Portfolio"])],
            )
            errors = check_generated_operations(
                spec_path=spec,
                customer_allowlist_path=CUSTOMER,
                tenanted_allowlist_path=TENANTED,
                require_tenanted=True,
            )
            self.assertTrue(any("partner-only operation present: GET /portfolio/summary" in error for error in errors))

    def test_missing_customer_operation_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            spec = Path(tmp) / "missing.json"
            write_spec(spec, self.customer_ops[1:] + self.tenanted_ops)
            errors = check_generated_operations(
                spec_path=spec,
                customer_allowlist_path=CUSTOMER,
                tenanted_allowlist_path=TENANTED,
                require_tenanted=True,
            )
            self.assertTrue(any("documented customer operation missing" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
