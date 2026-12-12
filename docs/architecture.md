# Target architecture

GitLab CE on a local kind cluster, built as code. Each commit moves boxes from planned to done.

Legend: green = done and applied, amber = this step, grey dashed = planned.

```mermaid
flowchart TB
  user["Browser in local env"]

  subgraph kind["kind cluster lab-dev (Docker, local env)"]
    subgraph cp["Control plane node"]
      ports["Host ports 80 and 443 mapped in"]
    end

    subgraph sys["Platform"]
      ms["metrics-server<br/>CPU and memory metrics"]
      cnpg["CloudNativePG operator<br/>runs PostgreSQL"]
      gw["Envoy Gateway<br/>Gateway API traffic entry"]
    end

    subgraph gl["Namespace gitlab"]
      web["GitLab webservice<br/>UI and API"]
      side["Sidekiq<br/>background jobs"]
      gitaly["Gitaly<br/>Git repositories"]
      db[("gitlab-db<br/>PostgreSQL 17, 2 pods")]
      redis[("Redis or Valkey<br/>cache and queues")]
      obj[("S3 compatible storage<br/>artifacts, uploads")]
      runner["GitLab Runner<br/>runs CI jobs as pods"]
    end
  end

  user --> ports --> gw --> web
  web --> db
  web --> redis
  web --> gitaly
  web --> obj
  side --> db
  side --> redis
  cnpg -. manages .-> db
  runner --> web

  classDef done fill:#C0DD97,stroke:#3B6D11,color:#173404
  classDef now fill:#FAC775,stroke:#854F0B,color:#412402
  classDef planned fill:#F1EFE8,stroke:#888780,color:#444441,stroke-dasharray:4 3

  class ports,ms,cnpg done
  class db now
  class gw,web,side,gitaly,redis,obj,runner planned
```

## Pieces

Full diagram with official AWS and GCP icons: [architecture.drawio](architecture.drawio).

| Job | Lab (kind) | Status | AWS (G10) | GCP (G10) |
|---|---|---|---|---|
| Entry | host ports 80/443, Envoy Gateway | ports done, gateway planned | Network Load Balancer | Cloud Load Balancing |
| Kubernetes | kind cluster `live/dev/cluster` | done | EKS | GKE |
| Metrics | metrics-server | done | metrics-server | built in |
| PostgreSQL | CloudNativePG `gitlab-db` | this step | RDS for PostgreSQL | Cloud SQL for PostgreSQL |
| Redis | Valkey pod | planned | ElastiCache (Valkey) | Memorystore |
| Object storage | S3 compatible pod | planned | S3 | Cloud Storage |
| Secrets, identity | Kubernetes Secrets | planned | Secrets Manager, EKS Pod Identity | Secret Manager, Workload Identity |
| GitLab | GitLab CE Helm chart | planned | same chart | same chart |
| CI jobs | GitLab Runner | planned | same chart | same chart |

Later (G10): the same GitLab unit on EKS, with RDS, ElastiCache and S3 replacing the in-cluster stand-ins.
