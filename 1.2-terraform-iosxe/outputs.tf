output "device_metadata" {
  description = "Safe device metadata used by this lab."

  value = {
    hostname           = var.device.hostname
    management_address = var.device.management_address
    platform           = var.device.platform
    site               = var.device.site
    role               = var.device.role
  }
}
 