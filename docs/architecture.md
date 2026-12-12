# Architecture

Source: [architecture.drawio](architecture.drawio). Regenerate the images with `make diagrams`.

## Layers

![Layers](img/layers.svg)

## Local env

![Local env](img/local-env.svg)

## AWS target

![AWS](img/aws.svg)

## GCP target

![GCP](img/gcp.svg)

## Service map

![Service map](img/service-map.svg)

## Pieces

| Job | Lab (kind) | Status | AWS (G10) | GCP (G10) |
|---|---|---|---|---|
| Entry | host ports 80/443, Envoy Gateway | ports done, gateway planned | Network Load Balancer | Cloud Load Balancing |
| Kubernetes | kind cluster `live/dev/cluster` | done | EKS | GKE |
| Metrics | metrics-server | done | metrics-server | built in |
| PostgreSQL | CloudNativePG `gitlab-db` | done | RDS for PostgreSQL | Cloud SQL for PostgreSQL |
| Redis | Valkey pod | planned | ElastiCache (Valkey) | Memorystore |
| Object storage | S3 compatible pod | planned | S3 | Cloud Storage |
| Secrets, identity | Kubernetes Secrets | planned | Secrets Manager, EKS Pod Identity | Secret Manager, Workload Identity |
| GitLab | GitLab CE Helm chart | planned | same chart | same chart |
| CI jobs | GitLab Runner | planned | same chart | same chart |

Later (G10): the same GitLab unit on EKS, with RDS, ElastiCache and S3 replacing the in-cluster stand-ins.
