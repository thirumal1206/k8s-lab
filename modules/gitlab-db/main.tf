resource "kubernetes_namespace_v1" "gitlab" {
  metadata {
    name = var.namespace
  }
}

# CNPG Cluster; the operator creates the pods, PVCs, Services and Secrets.
resource "kubernetes_manifest" "db" {
  manifest = {
    apiVersion = "postgresql.cnpg.io/v1"
    kind       = "Cluster"
    metadata = {
      name      = "gitlab-db"
      namespace = kubernetes_namespace_v1.gitlab.metadata[0].name
    }
    spec = {
      instances = var.instances
      imageName = var.postgres_image
      storage = {
        size = var.storage_size
      }
      bootstrap = {
        initdb = {
          database = "gitlabhq_production"
          owner    = "gitlab"
          # Required by GitLab; runs once at bootstrap.
          postInitApplicationSQL = [
            "CREATE EXTENSION IF NOT EXISTS pg_trgm",
            "CREATE EXTENSION IF NOT EXISTS btree_gist",
            "CREATE EXTENSION IF NOT EXISTS amcheck",
            "CREATE EXTENSION IF NOT EXISTS plpgsql",
          ]
        }
      }
    }
  }
}
