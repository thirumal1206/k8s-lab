include "root" {
  path = find_in_parent_folders("root.hcl")
}

terraform {
  source = "${get_repo_root()}/modules/metrics-server"
}

dependency "cluster" {
  config_path = "../../cluster"

  # CI has no cluster state, so validate gets fake outputs. Never used by plan or apply.
  mock_outputs = {
    endpoint               = "https://127.0.0.1:6443"
    client_certificate     = "mock"
    client_key             = "mock"
    cluster_ca_certificate = "mock"
  }
  mock_outputs_allowed_terraform_commands = ["validate"]
}

generate "provider" {
  path      = "provider.tf"
  if_exists = "overwrite_terragrunt"
  contents  = <<-EOT
    provider "helm" {
      kubernetes = {
        host                   = "${dependency.cluster.outputs.endpoint}"
        client_certificate     = <<-PEM
${dependency.cluster.outputs.client_certificate}
PEM
        client_key             = <<-PEM
${dependency.cluster.outputs.client_key}
PEM
        cluster_ca_certificate = <<-PEM
${dependency.cluster.outputs.cluster_ca_certificate}
PEM
      }
    }
  EOT
}

inputs = {
  chart_version = "3.13.0"
  # kind kubelets use self-signed certs; managed clusters (EKS, GKE) do not need this.
  extra_args = ["--kubelet-insecure-tls"]
}
