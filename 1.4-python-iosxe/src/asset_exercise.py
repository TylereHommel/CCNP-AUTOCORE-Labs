"""Repair the inventory index built from parsed device records."""

# Run from the repository root.
# python3 -B -m pytest -q -p no:cacheprovider 1.4-python-iosxe/tests/test_asset_exercise.py


def index_assets(assets: list[dict[str, str]]) -> dict[str, dict[str, str]]:
    """Index each asset by its serial number for later lookup."""
    inventory = {}

    for asset in assets:
        inventory[asset["pid"]] = asset

    return inventory
