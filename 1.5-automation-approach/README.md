# Objective 1.5: Selecting a Network Automation Approach

This portfolio artifact addresses AUTOCOR Objective 1.5:

> Select the network automation approach that meets technical and business
> requirements, considering infrastructure as code, low-code/no-code, and
> custom applications.

The goal is not to declare one tool "best." The appropriate choice depends on
the scope, supported interfaces, operating model, risk, and lifecycle of the
automation task.

## Decision Framework

Evaluate an automation requirement using these questions:

1. Is it a one-off action, a repeated configuration rollout, or long-lived
   desired state?
2. Does it need complex logic, API pagination, data transformation, retries,
   or integration with other systems?
3. Is a mature network module or provider available for the required device
   configuration?
4. What change control is required: Git review, approvals, a plan, audit
   records, or CI/CD?
5. Who will operate and maintain the solution?
6. What validation, verification, and blast-radius controls are needed?

## Tool Selection Guide

| Need | Recommended starting approach | Rationale |
| --- | --- | --- |
| Standard IOS-XE configuration across an inventory | Ansible | Inventory, reusable roles, network resource modules, and idempotent task execution fit repeatable changes. |
| Declarative desired state with plan/apply workflow | Terraform | State and `terraform plan` support reviewable lifecycle management when provider support is sufficient. |
| Custom API workflows and multi-system integration | Python | Handles conditional logic, pagination, rate limiting, retries, normalization, and testing. |
| API discovery or a one-time troubleshooting action | Postman or curl | Fast way to inspect an API, but not a production automation platform. |
| Form-based approval, notifications, or simple business workflows | Low-code/no-code or an ITSM workflow | Visual integrations can reduce custom code for straightforward workflows. |
| Complex production service | Custom Python application | Provides the control, testing, observability, and maintainability needed for complex behavior. |

## Important Constraints

- Ansible can be scheduled with AWX/Automation Controller, GitLab CI, cron, or
  another orchestrator. Scheduling alone is not a reason to select Python.
- Low-code tools can schedule jobs and call APIs. Custom code becomes more
  suitable when a workflow needs complex loops, transformations, retries, and
  robust tests.
- Terraform is valuable for its state and plan/apply model, but it only
  manages capabilities exposed reliably by its provider.
- Catalyst Center can provide inventory, provisioning, templates, compliance,
  and assurance. Its telemetry observes state; it is not Terraform state.
- Do not let multiple tools manage the same device resource. Assign one clear
  owner to each configuration domain to avoid conflicting source of truth.

## Scenario Decisions

### Branch Router Interface and ACL Baseline

**Requirement:** Apply a reviewed standard interface-description and ACL
baseline to 40 IOS-XE branch routers during a maintenance window. The network
team already has a device inventory and uses Git.

**Selection:** Ansible.

**Reasoning:** IOS-XE resource modules and inventory groups make the change
repeatable across the router fleet. A reusable role can hold the standard
tasks, while per-site values such as interface descriptions and ACL data are
provided through inventory variables. Idempotent module behavior supports
predictable reruns and Git-based review supports the change-control process.

**Caveat:** Idempotency depends on the module and state options in use. A task
should be scoped to the configuration it owns rather than assumed to preserve
every unrelated device setting.

### Nightly Inventory Collection to a CMDB

**Requirement:** Collect software versions, serial numbers, and interface
errors nightly, normalize the results, and update a CMDB REST API with
pagination, rate limits, and retries.

**Selection:** Python.

**Reasoning:** This is a multi-system data-processing workflow. Python is a
natural fit for pagination, backoff, data transformations, error handling,
structured reports, and unit tests. Ansible can call APIs and be scheduled,
but it is less natural as the primary implementation for complex data
processing.

### Desired State for a Small Standard Router Environment

**Requirement:** Define hostname, DNS domain, VLANs, and selected interface
state as reviewed desired state. Each change needs a plan before apply and a
record of managed state over time.

**Selection:** Terraform, when IOS-XE provider support covers the required
resources.

**Reasoning:** Terraform represents intended state declaratively and provides
a reviewable plan/apply lifecycle. State records the managed resources and Git
captures change history.

**Caveat:** Terraform introduces provider and state-management overhead. If a
needed IOS-XE feature is not supported reliably by the provider, Ansible or
Python may be a better implementation.

### Approved VLAN Service Request

**Requirement:** Non-network staff request a branch VLAN through a form. The
request needs manager approval and a change ticket before deployment.

**Selection:** Hybrid workflow: ITSM or low-code workflow plus Git-reviewed
Ansible deployment.

**Reasoning:** The service desk manages the form, approvals, and change
record. After approval, a Git-reviewed pipeline supplies approved data to
Ansible, which applies the VLAN only to the intended inventory group and
verifies the result.

**Ownership rule:** Terraform may replace Ansible if it is already the
organization's sole state owner for those VLANs, but both tools must not manage
the same VLAN configuration.

## Completion Evidence

This objective is complete when the learner can:

- select and justify an approach for several requirements;
- identify at least one limitation or risk in the selected approach;
- distinguish desired state, repeated configuration, custom integration, and
  business-process automation;
- explain why a hybrid design needs clear configuration ownership; and
- connect the decision to technical and business needs rather than choosing a
  tool by habit.
