device = {
  hostname           = "cat8000v"
  management_address = "10.10.20.48"
  platform           = "cat8000v"
  site               = "cml-lab"
  role               = "router"
}

iosxe_username = "cisco"
iosxe_password = "redacted"

domain_name = "lab.example"

vlans = {
  10 = {
    name = "AUTOMATION"
  }
}
extended_acls       = {}
ethernet_interfaces = {}
ospf                = null