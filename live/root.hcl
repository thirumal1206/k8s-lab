locals {
  env = read_terragrunt_config(find_in_parent_folders("env.hcl")).locals
}

# Local state; use S3 or GCS with locking outside the local env.
remote_state {
  backend = "local"
  generate = {
    path      = "backend.tf"
    if_exists = "overwrite_terragrunt"
  }
  config = {
    path = "${get_parent_terragrunt_dir()}/../.state/${path_relative_to_include()}/tofu.tfstate"
  }
}

inputs = local.env
