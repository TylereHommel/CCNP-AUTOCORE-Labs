"""AUTOCOR 1.4 practice starters. Each function runs offline."""

# With your virtual environment active, install the test dependencies once.
# python3 -m pip install pytest requests

# Run from the repository root.
# python3 -B -m pytest -xq -p no:cacheprovider 1.4-python-iosxe/tests/test_practice_round_two.py


def build_interface_commands(
    interface: str, description: str, enabled: bool
) -> list[str]:
    """Set the requested interface description and administrative state."""
    return [
        f"interface {interface}",
        f"description {interface}",
        "shutdown" if enabled else "no shutdown",
    ]


def build_vlan_commands(vlans: dict[int, str]) -> list[str]:
    """Build a VLAN and name command for each supplied ID and name, in input order."""
    commands = []
    for vlan_id, name in vlans.items():
        commands.append(f"vlan {vlan_id}")
        commands.append(f"name {vlan_id}")
    return commands


def build_ospf_interface_commands(interface: str, process_id: int, area: int) -> list[str]:
    """Enable the requested OSPF process and area on one interface."""
    return [f"interface {interface}", f"ip ospf {area} area {process_id}"]


def find_assets_missing_serial(assets: list[dict[str, str]]) -> list[str]:
    """Report hostnames whose serial number is absent, empty, or whitespace only."""
    missing = []
    for asset in assets:
        if asset.get("serial", "").strip():
            missing.append(asset["hostname"])
    return missing


def build_service_acl(
    name: str, client: str, server: str, port: int
) -> list[str]:
    """Permit TCP from one client to the server's specified port, then deny the rest."""
    return [
        f"ip access-list extended {name}",
        f"permit tcp any host {server} eq 443",
        "deny ip any any",
    ]


def select_rollout_hosts(
    devices: list[dict[str, str]], desired_description: str
) -> list[str]:
    """Select access switches whose interface description does not exactly match."""
    targets = []
    for device in devices:
        if device["role"] == "router":
            continue
        if device["description"].lower() == desired_description.lower():
            continue
        targets.append(device["hostname"])
    return targets
