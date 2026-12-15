from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from vlan_plan_exercise import plan_vlan  # noqa: E402


@pytest.mark.parametrize("role", ["router", "distribution"])
def test_skips_devices_outside_the_access_role(role: str) -> None:
    assert plan_vlan(role, {}, 20, "USERS") == []


def test_plans_rename_when_existing_vlan_has_wrong_name() -> None:
    assert plan_vlan("access", {20: "OLD"}, 20, "USERS") == ["vlan 20", "name USERS"]


def test_creates_missing_vlan_on_access_switch() -> None:
    assert plan_vlan("access", {}, 20, "USERS") == ["vlan 20", "name USERS"]


def test_skips_vlan_with_matching_id_and_name() -> None:
    assert plan_vlan("access", {20: "USERS"}, 20, "USERS") == []
