"""Repair a planner that builds VLAN commands for one device."""

# With your virtual environment active, install the test dependencies once.
# python3 -m pip install pytest requests

# Run from the repository root.
# python3 -B -m pytest -q -p no:cacheprovider 1.4-python-iosxe/tests/test_vlan_plan_exercise.py


def plan_vlan(
    role: str,
    current_vlans: dict[int, str],
    vlan_id: int,
    desired_name: str,
) -> list[str]:
    """Plan a VLAN change only on an access switch that needs it."""
    if role == "router":
        return []

    if vlan_id in current_vlans:
        return []

    return [f"vlan {vlan_id}", f"name {desired_name}"]
