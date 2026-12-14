# Objective 1.4: Python Automation for IOS-XE

This lab uses Python, `requests`, and RESTCONF/YANG JSON to manage IOS-XE
configuration. It follows Objective 1.4: construct a Python network automation
solution for configuration such as interfaces, ACLs, OSPF, and asset data.

The script is safe by default: without `--apply`, it prints the HTTP requests
it would send and never contacts a device.

## Setup

Use the shared AUTOCOR tooling environment:

```bash
cd ../tooling
uv run python -c "import requests, yaml"
```

Create an ignored local manifest and update the host and resource payloads:

```bash
cd ../1.4-python-iosxe
cp automation.example.yaml automation.yaml
```

## Dry Run

```bash
uv run --project ../tooling python src/iosxe_automation.py
```

The manifest is intentionally request-oriented. Each resource contains:

- `method`: `PATCH`, `PUT`, `POST`, or `DELETE`
- `path`: a RESTCONF data resource path derived from the target YANG model
- `payload`: the corresponding YANG JSON payload, when required

## Apply Later

Only apply after RESTCONF is enabled on the target device, the target YANG
model and payload have been reviewed, and a real dry run is understood.

```bash
export IOSXE_USERNAME="your-username"
export IOSXE_PASSWORD="your-password"
uv run --project ../tooling python src/iosxe_automation.py \
  --apply \
  --confirm-host "your-device-address"
```

`automation.yaml` and environment files are ignored by Git. Do not commit
device credentials.

## Troubleshooting Exercise

`src/exercise.py` contains intentional RESTCONF client defects. Fix the file
until this command passes:

```bash
uv run --project ../tooling pytest tests/test_exercise.py
```

The test suite mocks the HTTP client; it never contacts a router. Start by
running the test, read the traceback, and fix one failure at a time. Do not
change the test file.
