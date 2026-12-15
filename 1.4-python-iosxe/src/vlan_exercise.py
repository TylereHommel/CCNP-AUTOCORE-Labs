"""Repair the request that creates one named IOS-XE VLAN."""

# With your virtual environment active, install the test dependencies once.
# python3 -m pip install pytest requests

# Run from the repository root.
# python3 -B -m pytest -q -p no:cacheprovider 1.4-python-iosxe/tests/test_vlan_exercise.py

from requests import Session


def create_vlan(session: Session, host: str, vlan_id: int, name: str) -> None:
    url = f"https://{host}/restconf/data/Cisco-IOS-XE-native:native/vlan"
    vlan = {"id": vlan_id, "name": name}
    payload = {"Cisco-IOS-XE-vlan:vlan-list": vlan}

    response = session.post(
        url,
        headers={"Content-Type": "application/yang-data+json"},
        json=payload,
        timeout=10,
    )
    response.raise_for_status()
