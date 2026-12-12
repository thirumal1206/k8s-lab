# CNPG creates these; GitLab's global.psql values point at them.
output "host" {
  value = "gitlab-db-rw.${var.namespace}.svc"
}

output "password_secret" {
  value = "gitlab-db-app"
}
