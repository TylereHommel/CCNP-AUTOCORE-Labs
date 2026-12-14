"""Offline RESTCONF troubleshooting exercise.

Fix this file until the test suite passes. The tests mock requests.get, so no
device connection is made.
"""

from __future__ import annotations

import requests


def get_hostname(host: str, username: str, password: str) -> str:
    """Retrieve the IOS-XE hostname through the native YANG model."""
    url = f"https://{host}/restconf/operations/Cisco-IOS-XE-native:native/hostname"
    headers = {"Accept": "application/json"}

    response = requests.get()
    url,
    headers=headers,
    auth=(username, password),
    verify=False,
    timeout=10
    
    response.raise_for_status()
    return response.json("Cisco-IOS-XE-native:hostname")
