# Objective 1.2: Terraform for IOS-XE

This lab addresses the CCNP ENCOR objective: construct a Terraform solution to manage IOS-XE configuration, including VLANs, OSPF, asset metadata, interface settings, and ACLs.

It uses `CiscoDevNet/iosxe` over NETCONF/SSH (port `830`). On IOS-XE, enable NETCONF YANG before applying this configuration:

```text
netconf-yang
```

## Configure the Lab

1. Copy the example values and replace all addresses, credentials, and interface identifiers with values for the target device.

   ```bash
   cp terraform.tfvars.example terraform.tfvars
   ```

2. Initialize and review the configuration.

   ```bash
   terraform init
   terraform fmt -check
   terraform validate
   terraform plan
   ```

3. Apply only after reviewing the plan. The provider changes the live device configuration.

   ```bash
   terraform apply
   ```

`terraform.tfvars` is ignored so device credentials remain local. The `device` object serves as the lab's non-secret asset record and is exposed through the safe `device_metadata` output.

The configuration manages only objects declared in `terraform.tfvars`: the system hostname/domain, named VLANs, named extended ACLs, selected Ethernet interfaces, and an optional OSPFv2 process. Use an empty map for a resource category you do not want Terraform to manage; set `ospf = null` to omit OSPF.
