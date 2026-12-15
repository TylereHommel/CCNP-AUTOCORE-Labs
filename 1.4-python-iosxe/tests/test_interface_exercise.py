from __future__ import annotations

import sys
from pathlib import Path
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from interface_exercise import manage_description  # noqa: E402


URL = (
    "https://192.0.2.10/restconf/data/Cisco-IOS-XE-native:native/interface/Loopback=101/description"
)

def test_sets_loopback_description() -> None:
    session = Mock()

    manage_description(session, URL, "AUTOCOR lab")

    session.put.assert_called_once_with(
        URL,
        headers={"Content-Type": "application/yang-data+json"},
        json={"Cisco-IOS-XE-native:description": "AUTOCOR lab"},
        timeout=10,
    )
    session.put.return_value.raise_for_status.assert_called_once_with()
