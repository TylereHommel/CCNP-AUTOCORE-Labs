variable "device" {
  description = "Non-secret metadata for the IOS-XE lab device."

  type = object({
    hostname           = string
    management_address = string
    platform           = string
    site               = string
    role               = string
  })

  nullable = false
}

variable "iosxe_username" {
  description = "Username for IOS-XE NETCONF authentication."
  type        = string
  sensitive   = true
  nullable    = false
}

variable "iosxe_password" {
  description = "Password for IOS-XE NETCONF authentication."
  type        = string
  sensitive   = true
  nullable    = false
}

variable "domain_name" {
  description = "DNS domain configured on the device."
  type        = string
  default     = "lab.example"
  nullable    = false
}

variable "vlans" {
  description = "VLANs to manage, keyed by VLAN ID."

  type = map(object({
    name     = string
    shutdown = optional(bool, false)
  }))

  default  = {}
  nullable = false

  validation {
    condition     = alltrue([for vlan_id in keys(var.vlans) : tonumber(vlan_id) >= 1 && tonumber(vlan_id) <= 4094])
    error_message = "VLAN map keys must be numeric VLAN IDs from 1 through 4094."
  }
}

variable "ethernet_interfaces" {
  description = "Ethernet interfaces to manage, keyed by the interface name suffix (for example, 1 or 1/0/1)."

  type = map(object({
    type               = string
    description        = optional(string)
    ipv4_address       = optional(string)
    ipv4_address_mask  = optional(string)
    shutdown           = optional(bool, false)
    ip_access_group_in = optional(string)
  }))

  default  = {}
  nullable = false

  validation {
    condition = alltrue([
      for interface in values(var.ethernet_interfaces) :
      (interface.ipv4_address == null && interface.ipv4_address_mask == null) ||
      (interface.ipv4_address != null && interface.ipv4_address_mask != null)
    ])
    error_message = "An interface IPv4 address and mask must be supplied together."
  }
}

variable "extended_acls" {
  description = "Named IPv4 extended ACLs, keyed by ACL name."

  type = map(list(object({
    sequence                = number
    ace_rule_action         = optional(string)
    ace_rule_protocol       = optional(string)
    remark                  = optional(string)
    source_any              = optional(bool)
    source_host             = optional(string)
    source_prefix           = optional(string)
    source_prefix_mask      = optional(string)
    source_port_equal       = optional(string)
    destination_any         = optional(bool)
    destination_host        = optional(string)
    destination_prefix      = optional(string)
    destination_prefix_mask = optional(string)
    destination_port_equal  = optional(string)
    log                     = optional(bool)
  })))

  default  = {}
  nullable = false
}

variable "ospf" {
  description = "Optional OSPFv2 process configuration. Set to null when the lab does not need OSPF."

  type = object({
    process_id            = number
    router_id             = string
    log_adjacency_changes = optional(bool, true)
    networks = list(object({
      ip       = string
      wildcard = string
      area     = optional(string, "0")
    }))
  })

  default  = null
  nullable = true
}