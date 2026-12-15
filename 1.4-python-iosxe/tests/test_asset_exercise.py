from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from asset_exercise import index_assets  # noqa: E402


def test_index_keeps_two_switches_of_the_same_model() -> None:
    first = {"hostname": "sw1", "pid": "C9300-24T", "serial": "LAB001"}
    second = {"hostname": "sw2", "pid": "C9300-24T", "serial": "LAB002"}

    assert index_assets([first, second]) == {"LAB001": first, "LAB002": second}
