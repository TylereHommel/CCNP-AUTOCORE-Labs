# CCNP AUTOCORE Labs - AI Handoff

## Purpose

This repository is a hands-on learning portfolio for Cisco network automation,
aligned to CCNP ENCOR / automation-focused objectives. The learner is building
small, reviewable IOS-XE labs while learning the tooling and the reasoning
behind each approach.

The preferred learning style is incremental:

- explain the goal and the relevant network/API concept first;
- make small changes rather than replacing the learner's work;
- use safe validation and dry runs before any change to a live device;
- keep credentials and device-specific data local and out of Git;
- help diagnose failures one step at a time.

## Overall Goals

1. Become comfortable automating Cisco IOS-XE devices with multiple tools.
2. Learn when to use Ansible, Terraform, RESTCONF/YANG, and Python.
3. Build an evidence-based portfolio of working labs, rather than only reading
   theory.
4. Practice safe change workflows: validate, plan/dry-run, review, apply, and
   verify.
5. Develop reusable skills in YAML, Terraform HCL, Python, Git, APIs, NETCONF,
   RESTCONF, and YANG data models.

## Repository Location and Layout

Repository root:

```text
~/projects/CCNP-AUTOCORE-Labs
```

```text
CCNP-AUTOCORE-Labs/
├── 1.1-ansible-playbook-iosxe/  # Existing IOS-XE Ansible playbook lab
├── 1.2-terraform-iosxe/         # Terraform IOS-XE configuration lab
├── 1.4-python-iosxe/            # Python + RESTCONF IOS-XE lab (currently untracked)
├── tooling/                      # Shared local Python/Ansible tooling environment
└── AI_HANDOFF.md                 # This document
```

The current Git branch is `1.4-python-iosxe`. Branches also exist for
`1.2-Terraform-IOSxe`, `1.3-RestConf+Yang-Network-Managment`, and `main`.
The local worktree intentionally has uncommitted work; do not discard or reset
it while assisting.

## Shared Tooling

`tooling/` provides a shared `uv`-managed Python environment for the labs.
It includes Ansible, Cisco collections, requests, ncclient, pyATS/Genie,
pytest, ruff, and related packages.

### Required Virtual Environment Packages

Use Python `>=3.12,<3.13` and create the environment from
`tooling/pyproject.toml` and `tooling/uv.lock`. The direct runtime packages
are:

- `ansible-core==2.21.7`
- `ansible-lint>=25.12,<27`
- `cryptography>=43,<47`
- `dnacentersdk>=2.10,<3`
- `httpx>=0.28,<1`
- `jmespath>=1.0,<2`
- `jsonschema>=4.23,<5`
- `meraki>=1.52,<2`
- `ncclient>=0.6.16,<1`
- `paramiko>=3.5,<4`
- `pydantic>=2.10,<3`
- `PyYAML>=6.0,<7`
- `requests>=2.32,<3`
- `tenacity>=9.0,<10`

The default `uv` environment also installs these dependency groups:

- AI tooling: `fastmcp>=2.0,<3` and `openai>=1.60,<3`
- Testing and validation: `genie>=25.1`, `pyats[full]>=25.1`,
  `pytest>=8.3,<10`, and `ruff>=0.9,<1`

Install the Ansible collections separately from
`tooling/collections-requirements.yml`: `cisco.ios==11.7.1`,
`ansible.netcommon==8.8.0`, and `ansible.utils==6.1.1`. They are installed
under `tooling/.venv/collections`, rather than by `pip` or `uv`.

`uv.lock` records all resolved transitive packages and exact versions; do not
maintain that generated dependency list manually in this document. Terraform,
its providers, Docker Compose, and CML are external tools or services, not
packages in this Python virtual environment.

Useful commands:

```bash
cd ~/projects/CCNP-AUTOCORE-Labs/tooling
uv run python --version
uv run ansible --version
uv run ansible-galaxy collection list
```

Terraform is installed separately. Terraform provider data lives in untracked
`.terraform/` directories inside individual labs.

## Lesson 1.1 - Ansible Playbook for IOS-XE

Path: `1.1-ansible-playbook-iosxe/`

### Objective

Use Ansible and the `cisco.ios` collection to configure an IOS-XE Cat8000v
device declaratively.

### Current Lab Content

The playbook at `playbooks/configure-cat8k.yml`:

- gathers a device report through the `device_report` role;
- configures descriptions and enabled state for `Loopback101` and `Vlan20`;
- assigns `10.101.101.1/32` to `Loopback101`;
- creates the `ACL-AUTOCORE-1.1-HTTPS` extended IPv4 ACL;
- configures OSPF process `1` and advertises `10.101.101.0/24`;
- saves the configuration only when a task reports a change.

Supporting files:

- `inventory/inventory.yml` - target inventory;
- `inventory/group_vars/california/vault.yml` - tracked encrypted vault file;
- `playbooks/roles/device_report/` - facts/reporting role;
- `device-facts/cat8000v.txt` - collected device facts.

### Learning Outcomes

- Understand inventories, group variables, roles, tasks, handlers, and
  idempotency.
- Use resource modules such as `ios_interfaces`, `ios_l3_interfaces`,
  `ios_acls`, and `ios_ospfv2`.
- Validate a proposed network configuration before running it against a device.

## Lesson 1.2 - Terraform for IOS-XE

Path: `1.2-terraform-iosxe/`

### Objective

Build a Terraform solution that manages IOS-XE configuration through
NETCONF/SSH (port `830`) using the `CiscoDevNet/iosxe` provider. IOS-XE must
have `netconf-yang` enabled before a real apply.

### Current Lab Content

The configuration manages only values declared in `terraform.tfvars`:

- system hostname and DNS domain;
- named VLANs;
- named extended IPv4 ACLs;
- selected Ethernet interfaces, including optional inbound ACLs;
- an optional OSPFv2 process;
- non-secret device metadata exposed as a safe output.

Key files:

- `main.tf` - resource definitions;
- `variables.tf` - typed inputs and validation;
- `providers.tf` / `versions.tf` - provider and Terraform constraints;
- `outputs.tf` - non-secret metadata and managed-resource outputs;
- `terraform.tfvars.example` - safe starting template;
- `README.md` - setup and safety instructions.

### Safe Workflow

```bash
cd ~/projects/CCNP-AUTOCORE-Labs/1.2-terraform-iosxe
cp terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars with the real lab values; do not commit it.
terraform init
terraform fmt -check
terraform validate
terraform plan
# Run `terraform apply` only after reviewing the plan.
```

### Learning Outcomes

- Model desired network state as typed Terraform input data.
- Understand Terraform lifecycle commands, plans, state, providers, and outputs.
- Compare declarative Terraform management with Ansible playbooks.
- Apply only limited, intentional configuration to a live device.

## Lesson 1.3 - RESTCONF and YANG Network Management

There is a branch named `1.3-RestConf+Yang-Network-Managment`, but no separate
lesson directory or implementation is currently present in this worktree.

### Intended Objective

Learn how IOS-XE exposes configuration and operational data through RESTCONF,
and how YANG models define the data paths and JSON payload shapes used by API
clients.

### Suggested Lesson Structure

1. Enable and verify RESTCONF safely on a lab device.
2. Retrieve a small read-only resource, such as hostname or interface state.
3. Identify the native IOS-XE YANG model and RESTCONF data path.
4. Compare `GET`, `PATCH`, `PUT`, `POST`, and `DELETE`.
5. Make one reviewed configuration change, then verify it with a follow-up
   read.
6. Record expected response codes and rollback considerations.

## Lesson 1.4 - Python Automation for IOS-XE

Path: `1.4-python-iosxe/`

This directory is currently untracked by Git, so preserve its contents and add
it deliberately when it is ready.

### Objective

Use Python, `requests`, RESTCONF, and YANG JSON to create a safer IOS-XE
automation client for interfaces, ACLs, OSPF, and asset/configuration data.

### Current Lab Content

- `src/iosxe_automation.py` reads a YAML request manifest and supports:
  - safe dry-run mode by default;
  - explicit `--apply` opt-in;
  - host confirmation via `--confirm-host`;
  - credentials supplied only through `IOSXE_USERNAME` and `IOSXE_PASSWORD`;
  - request methods `DELETE`, `PATCH`, `POST`, and `PUT`;
  - manifest validation and HTTP error handling.
- `automation.example.yaml` contains a placeholder hostname request.
- `src/exercise.py` is an intentional RESTCONF troubleshooting exercise.
- `tests/test_exercise.py` mocks HTTP requests and defines the expected
  `get_hostname()` behavior; it never contacts a router.
- `README.md` explains setup, dry-run, apply safeguards, and the exercise.

### Safe Workflow

```bash
cd ~/projects/CCNP-AUTOCORE-Labs/1.4-python-iosxe
cp automation.example.yaml automation.yaml
# Edit only the ignored local manifest.
uv run --project ../tooling python src/iosxe_automation.py
uv run --project ../tooling pytest tests/test_exercise.py
```

To apply to a real device, RESTCONF must be enabled and the user must first
review the request paths and YANG JSON payloads:

```bash
export IOSXE_USERNAME="your-username"
export IOSXE_PASSWORD="your-password"
uv run --project ../tooling python src/iosxe_automation.py \
  --apply \
  --confirm-host "your-device-address"
```

### Learning Outcomes

- Build and validate RESTCONF URLs and YANG JSON payloads.
- Use Python requests, headers, authentication, TLS settings, timeouts, and
  error handling.
- Separate reusable automation code from device-specific local data.
- Write and use mocked tests without needing network hardware.

## Important Safety and Collaboration Rules

- Never commit passwords, API tokens, private inventories, local environment
  files, or real device configurations.
- Treat `terraform apply`, Ansible playbook runs, and Python `--apply` as
  live-device changes. Explain their impact and require a reviewed plan or dry
  run first.
- Do not change tests merely to make an exercise pass; fix the implementation.
- Preserve the learner's structure and explain unfamiliar commands before
  using them.
- Prefer small, understandable improvements over an elaborate framework.
- Check the current Git status before editing, because active work is
  intentionally uncommitted.

## Recommended Next Steps

1. Complete the Python RESTCONF troubleshooting exercise until its test passes.
2. Add focused tests for manifest validation and dry-run behavior if the Python
   lab expands.
3. Create the Lesson 1.3 RESTCONF/YANG lab as a short read-first exercise that
   leads naturally into Lesson 1.4.
4. Run formatting/validation checks for Lesson 1.2 before any device apply.
5. Once each lesson is understood and verified, commit it as a small,
   descriptive Git commit.
