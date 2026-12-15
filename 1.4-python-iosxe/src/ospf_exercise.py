"""Repair the function that builds IOS-XE OSPF configuration commands."""

# With your virtual environment active, install the test dependencies once.
# python3 -m pip install pytest requests

# Run from the repository root.
# python3 -B -m pytest -q -p no:cacheprovider 1.4-python-iosxe/tests/test_ospf_exercise.py

from ipaddress import IPv4Network


def build_ospf_commands(process_id: int, prefix: str, area: int) -> list[str]:
    network = IPv4Network(prefix)
    wildcard = network.netmask

    return [
        f"router ospf {process_id}",
        f"network {network.network_address} {wildcard} area {area}",
    ]
