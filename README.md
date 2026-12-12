# k8s-lab

GitLab on Kubernetes, built with OpenTofu and Terragrunt. Runs on kind in the local env; AWS and GCP targets are in [docs/architecture.md](docs/architecture.md).

![Layers](docs/img/layers.svg)

    modules/          reusable OpenTofu modules, no environment values
    live/root.hcl     shared state and inputs
    live/<env>/       env.hcl plus one folder per unit

Usage: `make plan ENV=dev UNIT=cluster`, then `make apply`. Versions are pinned in `.tool-versions`. `make diagrams` rebuilds the architecture images.
