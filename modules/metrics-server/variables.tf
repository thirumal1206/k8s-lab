variable "chart_version" {
  type = string
}

variable "extra_args" {
  description = "Extra container args, e.g. --kubelet-insecure-tls for kind."
  type        = list(string)
  default     = []
}
