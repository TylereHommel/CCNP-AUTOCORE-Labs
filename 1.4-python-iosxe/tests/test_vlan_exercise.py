from __future__ import annotations

import sys
from pathlib import Path
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from vlan_exercise import create_vlan  # noqa: E402


def test_creates_named_vlan() -> None:
    session = Mock()

    create_vlan(session, "192.0.2.10", 20, "USERS")

    session.post.assert_called_once_with(
        "https://192.0.2.10/restconf/data/Cisco-IOS-XE-native:native/vlan",
        headers={"Content-Type": "application/yang-data+json"},
        json={"Cisco-IOS-XE-vlan:vlan-list": [{"id": 20, "name": "USERS"}]},
        timeout=10,
    )
    session.post.return_value.raise_for_status.assert_called_once_with()
