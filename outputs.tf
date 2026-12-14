output "device_metadata" {
  description = "Safe asset metadata used by this lab."

  value = {
    hostname           = var.device.hostname
    management_address = var.device.management_address
    platform           = var.device.platform
    site               = var.device.site
    role               = var.device.role
  }
}

output "managed_resources" {
  description = "Configuration objects Terraform manages on the IOS-XE device."

  value = {
    acls       = keys(iosxe_access_list_extended.managed)
    interfaces = keys(iosxe_interface_ethernet.managed)
    ospf       = var.ospf == null ? null : iosxe_ospf.managed[0].process_id
    vlans      = keys(iosxe_vlan.managed)
  }
}