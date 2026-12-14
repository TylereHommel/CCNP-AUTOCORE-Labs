resource "iosxe_system" "identity" {
  hostname       = var.device.hostname
  ip_domain_name = var.domain_name
}

resource "iosxe_vlan" "managed" {
  for_each = var.vlans

  vlan_id  = each.key
  name     = each.value.name
  shutdown = each.value.shutdown
}

resource "iosxe_access_list_extended" "managed" {
  for_each = var.extended_acls

  name    = each.key
  entries = each.value
}

resource "iosxe_interface_ethernet" "managed" {
  for_each = var.ethernet_interfaces

  type                      = each.value.type
  name                      = each.key
  description               = each.value.description
  ipv4_address              = each.value.ipv4_address
  ipv4_address_mask         = each.value.ipv4_address_mask
  shutdown                  = each.value.shutdown
  ip_access_group_in        = each.value.ip_access_group_in
  ip_access_group_in_enable = each.value.ip_access_group_in != null

  depends_on = [iosxe_access_list_extended.managed]
}

resource "iosxe_ospf" "managed" {
  count = var.ospf == null ? 0 : 1

  process_id            = var.ospf.process_id
  router_id             = var.ospf.router_id
  log_adjacency_changes = var.ospf.log_adjacency_changes
  networks              = var.ospf.networks
}