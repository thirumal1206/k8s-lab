include "root" {
  path = find_in_parent_folders("root.hcl")
}

terraform {
  source = "${get_repo_root()}/modules/kind-cluster"
}

inputs = {
  name    = "lab-dev"
  workers = 2
}
