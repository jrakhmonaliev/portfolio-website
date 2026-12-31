variable "subscription_id" {
  description = "Azure subscription ID."
  type        = string
  default     = null
}

variable "project_name" {
  description = "Resource name prefix."
  type        = string
  default     = "portfolio"
}

variable "location" {
  description = "Azure deployment region."
  type        = string
  default     = "denmarkeast"
}

variable "vm_size" {
  description = "Azure Linux VM SKU (Standard_B1s is the smallest reliable 1 GB RAM SKU for Ubuntu 24.04 + Docker)."
  type        = string
  default     = "Standard_B1s"
}

variable "admin_username" {
  description = "SSH username on the VM."
  type        = string
  default     = "azureuser"
}

variable "ssh_public_key_path" {
  description = "Path to local SSH public key."
  type        = string
  default     = "~/.ssh/id_ed25519.pub"
}

variable "domain_name" {
  description = "Optional custom domain name for DNS output."
  type        = string
  default     = "java-rakhmonaliev.uz"
}
