variable "name" {
  description = "Cluster name."
  type        = string
}

variable "node_image" {
  description = "kindest/node image; pins the Kubernetes version."
  type        = string
}

variable "workers" {
  description = "Number of worker nodes."
  type        = number
  default     = 2
  validation {
    condition     = var.workers >= 0 && var.workers <= 5
    error_message = "workers must be between 0 and 5."
  }
}
