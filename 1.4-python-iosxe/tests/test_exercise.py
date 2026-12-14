from __future__ import annotations

import sys
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from exercise import get_hostname  # noqa: E402


def test_get_hostname_uses_restconf_yang_json() -> None:
    response = Mock()
    response.json.return_value = {"Cisco-IOS-XE-native:hostname": "cat8000v"}

    with patch("exercise.requests.get", return_value=response) as mock_get:
        hostname = get_hostname("192.0.2.10", "cisco", "password")

    assert hostname == "cat8000v"
    response.raise_for_status.assert_called_once_with()
    mock_get.assert_called_once_with(
        "https://192.0.2.10/restconf/data/Cisco-IOS-XE-native:native/hostname",
        headers={"Accept": "application/yang-data+json"},
        auth=("cisco", "password"),
        verify=False,
        timeout=10,
    )
