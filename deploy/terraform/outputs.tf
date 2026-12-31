output "public_ip" {
  description = "Static public IPv4 address of the Azure VM."
  value       = azurerm_public_ip.main.ip_address
}

output "ssh_command" {
  description = "SSH into the VM once provisioned."
  value       = "ssh ${var.admin_username}@${azurerm_public_ip.main.ip_address}"
}

output "dns_a_record" {
  description = "Point your domain's A record to this IP."
  value       = "A  @  ${azurerm_public_ip.main.ip_address}  (${var.domain_name})"
}
