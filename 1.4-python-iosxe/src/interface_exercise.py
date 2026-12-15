"""Repair this interface automation function using the mocked test.

The caller supplies an authenticated session and the full RESTCONF URL for
the interface description leaf. The mock API expects a YANG JSON object.
"""

# With your virtual environment active, install the test dependencies once.
# python3 -m pip install pytest requests

# Run from the repository root.
# python3 -B -m pytest -q -p no:cacheprovider 1.4-python-iosxe/tests/test_interface_exercise.py

from requests import Session


DESCRIPTION = "Cisco-IOS-XE-native:description"
YANG_JSON = "application/yang-data+json"


def manage_description(session: Session, url: str, desired_description: str) -> None:
    """Set the description of the interface identified by the URL."""
    response = session.put(
        url,
        headers={"Content-Type": YANG_JSON},
        data={DESCRIPTION: desired_description},
        timeout=10,
    )
    response.raise_for_status()
