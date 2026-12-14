This section will cover objective 1.2 of CCNP Auto Core. 
"Construct a network automation solution with Terraform to manage configurations such as VLANs, 
OSPF, asset management, interface settings, and ACLs."

The terraform provider is CiscoDevNet/iosxe
The tranport/connection type is netconf over ssh at port 830
IOS-XE prerequisite: netconf-yang
terraform.tfvars is ignored to keep it out of the output and ensure its only referenced.

:'terraform init' initializes/downloads provider plugins specified in versions.tf and creates .terraform.lock.hcl
:'terraform validate' validates the configuration of your .tf files.
:'terraform providers' shows what provider terraform is requiring to be present in configuration. Based on terraform providers in versions.tf
