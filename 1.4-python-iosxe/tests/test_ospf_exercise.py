from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from ospf_exercise import build_ospf_commands  # noqa: E402


def test_builds_ospf_network_command_with_wildcard() -> None:
    commands = build_ospf_commands(1, "10.101.101.0/24", 0)

    assert commands == [
        "router ospf 1",
        "network 10.101.101.0 0.0.0.255 area 0",
    ]
