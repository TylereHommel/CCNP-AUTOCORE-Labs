from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from acl_exercise import build_https_acl  # noqa: E402


def test_https_exception_precedes_the_catch_all_deny() -> None:
    commands = build_https_acl("AUTOCORE-HTTPS", "192.0.2.20")

    assert commands == [
        "ip access-list extended AUTOCORE-HTTPS",
        "permit tcp any host 192.0.2.20 eq 443",
        "deny ip any any",
    ]
