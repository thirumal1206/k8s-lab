resource "helm_release" "this" {
  name       = "metrics-server"
  namespace  = "kube-system"
  repository = "https://kubernetes-sigs.github.io/metrics-server/"
  chart      = "metrics-server"
  version    = var.chart_version

  values = [yamlencode({
    args = var.extra_args
  })]
}
