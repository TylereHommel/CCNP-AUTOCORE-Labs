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