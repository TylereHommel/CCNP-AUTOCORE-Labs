from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from practice_round_two import (  # noqa: E402
    build_interface_commands,
    build_ospf_interface_commands,
    build_service_acl,
    build_vlan_commands,
    find_assets_missing_serial,
    select_rollout_hosts,
)


def test_interface_description() -> None:
    commands = build_interface_commands("Loopback102", "Monitoring source", True)
    assert commands[:2] == ["interface Loopback102", "description Monitoring source"]


@pytest.mark.parametrize("enabled, command", [(True, "no shutdown"), (False, "shutdown")])
def test_interface_administrative_state(enabled: bool, command: str) -> None:
    assert build_interface_commands("Loopback102", "Monitoring source", enabled)[2:] == [command]


def test_vlan_batch() -> None:
    assert build_vlan_commands({30: "VOICE", 20: "USERS"}) == [
        "vlan 30", "name VOICE", "vlan 20", "name USERS",
    ]


def test_empty_vlan_batch() -> None:
    assert build_vlan_commands({}) == []


def test_ospf_interface_assignment() -> None:
    assert build_ospf_interface_commands("GigabitEthernet2", 10, 2) == [
        "interface GigabitEthernet2",
        "ip ospf 10 area 2",
    ]


def test_asset_report_lists_devices_missing_serials() -> None:
    assets = [
        {"hostname": "sw1", "serial": "LAB001"},
        {"hostname": "sw2", "serial": ""},
        {"hostname": "sw3"},
        {"hostname": "sw4", "serial": "  "},
    ]
    assert find_assets_missing_serial(assets) == ["sw2", "sw3", "sw4"]


def test_acl_scopes_the_permit_to_one_client() -> None:
    commands = build_service_acl("LAB-SERVICE", "192.0.2.10", "192.0.2.20", 443)
    assert commands[1] == "permit tcp host 192.0.2.10 host 192.0.2.20 eq 443"


def test_acl_uses_the_requested_destination_port() -> None:
    commands = build_service_acl("LAB-SERVICE", "192.0.2.10", "192.0.2.20", 8443)
    assert commands[1].endswith(" eq 8443")


def test_acl_ends_with_catch_all_deny() -> None:
    commands = build_service_acl("LAB-SERVICE", "192.0.2.10", "192.0.2.20", 443)
    assert commands[0] == "ip access-list extended LAB-SERVICE"
    assert commands[-1] == "deny ip any any"


def test_rollout_is_limited_to_access_switches() -> None:
    devices = [
        {"hostname": "dist1", "role": "distribution", "description": "Old"},
        {"hostname": "sw1", "role": "access", "description": "Old"},
    ]
    assert select_rollout_hosts(devices, "Uplink") == ["sw1"]


def test_rollout_requires_an_exact_description_match() -> None:
    devices = [
        {"hostname": "sw1", "role": "access", "description": "Uplink"},
        {"hostname": "sw2", "role": "access", "description": "uplink"},
    ]
    assert select_rollout_hosts(devices, "Uplink") == ["sw2"]
