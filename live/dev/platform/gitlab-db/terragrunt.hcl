include "root" {
  path = find_in_parent_folders("root.hcl")
}

terraform {
  source = "${get_repo_root()}/modules/gitlab-db"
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

# The Cluster CRD is installed by the operator.
dependencies {
  paths = ["../cnpg-operator"]
}

generate "provider" {
  path      = "provider.tf"
  if_exists = "overwrite_terragrunt"
  contents  = <<-EOT
    provider "kubernetes" {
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
  EOT
}

inputs = {
  postgres_image = "ghcr.io/cloudnative-pg/postgresql:17"
}
