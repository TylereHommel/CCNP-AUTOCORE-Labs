#!/usr/bin/env python3
"""Apply a reviewed RESTCONF request manifest to one IOS-XE device."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

import requests
import yaml

YANG_JSON = "application/yang-data+json"
ALLOWED_METHODS = {"DELETE", "PATCH", "POST", "PUT"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        default="automation.yaml",
        type=Path,
        help="Path to the YAML request manifest (default: automation.yaml).",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Send requests to the device. Omit for a safe dry run.",
    )
    parser.add_argument(
        "--confirm-host",
        help="Required with --apply; must exactly match device.host.",
    )
    return parser.parse_args()


def load_manifest(path: Path) -> dict[str, Any]:
    try:
        manifest = yaml.safe_load(path.read_text(encoding="utf-8"))
    except FileNotFoundError as error:
        raise ValueError(f"Manifest not found: {path}") from error
    except yaml.YAMLError as error:
        raise ValueError(f"Invalid YAML in {path}: {error}") from error

    if not isinstance(manifest, dict):
        raise TypeError("The manifest must be a YAML mapping.")

    device = manifest.get("device")
    resources = manifest.get("resources")
    if not isinstance(device, dict) or not isinstance(device.get("host"), str):
        raise TypeError("device.host must be a string.")
    if device["host"] == "CHANGE-ME":
        raise ValueError("Replace device.host before running the manifest.")
    if not isinstance(resources, list) or not resources:
        raise ValueError("resources must be a non-empty list.")

    for index, resource in enumerate(resources, start=1):
        if not isinstance(resource, dict):
            raise TypeError(f"Resource {index} must be a mapping.")
        method = resource.get("method")
        path = resource.get("path")
        if method not in ALLOWED_METHODS:
            raise ValueError(f"Resource {index} has an unsupported method: {method!r}.")
        if not isinstance(path, str) or not path.startswith("/restconf/data/"):
            raise ValueError(
                f"Resource {index} path must start with /restconf/data/."
            )

    return manifest


def print_request(host: str, resource: dict[str, Any]) -> None:
    name = resource.get("name", "Unnamed resource")
    method = resource["method"]
    url = f"https://{host}{resource['path']}"
    print(f"\n{name}\n{method} {url}")
    if "payload" in resource:
        print(json.dumps(resource["payload"], indent=2, sort_keys=True))


def apply_manifest(manifest: dict[str, Any], confirmed_host: str | None) -> None:
    device = manifest["device"]
    host = device["host"]
    if confirmed_host != host:
        raise ValueError("--apply requires --confirm-host matching device.host.")

    username = os.environ.get("IOSXE_USERNAME")
    password = os.environ.get("IOSXE_PASSWORD")
    if not username or not password:
        raise ValueError("Set IOSXE_USERNAME and IOSXE_PASSWORD before using --apply.")

    session = requests.Session()
    session.auth = (username, password)
    session.headers.update({"Accept": YANG_JSON, "Content-Type": YANG_JSON})
    verify_tls = bool(device.get("verify_tls", True))

    for resource in manifest["resources"]:
        print_request(host, resource)
        response = session.request(
            method=resource["method"],
            url=f"https://{host}{resource['path']}",
            json=resource.get("payload"),
            timeout=15,
            verify=verify_tls,
        )
        response.raise_for_status()
        print(f"Response: {response.status_code}")


def main() -> int:
    args = parse_args()
    try:
        manifest = load_manifest(args.manifest)
        host = manifest["device"]["host"]
        if args.apply:
            apply_manifest(manifest, args.confirm_host)
        else:
            print("Dry run: no requests will be sent.")
            for resource in manifest["resources"]:
                print_request(host, resource)
    except (requests.RequestException, TypeError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
