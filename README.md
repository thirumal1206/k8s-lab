# k8s-lab

Local Kubernetes lab on kind, built with OpenTofu and Terragrunt.

    modules/          reusable OpenTofu modules, no environment values
    live/root.hcl     shared state and inputs
    live/<env>/       env.hcl plus one folder per unit

Usage: `make plan ENV=dev UNIT=cluster`, then `make apply`. Versions are pinned in `.tool-versions`.
