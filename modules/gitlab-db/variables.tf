variable "namespace" {
  type    = string
  default = "gitlab"
}

variable "instances" {
  description = "PostgreSQL pods: 1 primary, the rest streaming replicas."
  type        = number
  default     = 2
}

variable "postgres_image" {
  description = "GitLab 19 supports PostgreSQL 17 and 18."
  type        = string
}

variable "storage_size" {
  type    = string
  default = "5Gi"
}
