"""Repair the order of the generated IOS-XE ACL rules."""

# Run from the repository root.
# python3 -B -m pytest -q -p no:cacheprovider 1.4-python-iosxe/tests/test_acl_exercise.py


def build_https_acl(name: str, server: str) -> list[str]:
    """Build a new extended IPv4 ACL that permits HTTPS to one server."""
    return [
        f"ip access-list extended {name}",
        "deny ip any any",
        f"permit tcp any host {server} eq 443",
    ]
