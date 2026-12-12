"""Builds docs/architecture.drawio. Edit this file, run `python3 docs/diagrams.py`, then open the .drawio in VS Code.

Status per lab piece lives in STATUS; change it with every commit.
"""
from pathlib import Path
from xml.sax.saxutils import escape

STATUS = {  # done | now | planned (target = actor or cloud piece, no status)
    "ports": "done", "kind": "done", "metrics": "done", "cnpg": "done",
    "db": "done",
    "gateway": "planned", "gitlab": "planned", "redis": "planned", "obj": "planned",
    "secrets": "planned", "runner": "planned", "target": "target",
}
COLORS = {
    "done": "fillColor=#E7F6EC;strokeColor=#3B6D11;",
    "now": "fillColor=#FFF0E5;strokeColor=#D97706;strokeWidth=2;",
    "planned": "fillColor=#F2F4F7;strokeColor=#888780;dashed=1;",
    "target": "fillColor=#FFFFFF;strokeColor=#5A626E;",
}
BOX = "rounded=1;whiteSpace=wrap;html=1;fontSize=13;"
DB = "shape=cylinder3;boundedLbl=1;size=8;whiteSpace=wrap;html=1;fontSize=13;"
EDGE = "edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;fontSize=11;strokeColor=#5A626E;"
ASYNC = EDGE + "dashed=1;"
GROUP = "container=1;pointerEvents=0;collapsible=0;recursiveResize=0;html=1;whiteSpace=wrap;verticalAlign=top;align=left;spacingLeft=8;fontSize=13;fontStyle=1;"
AWS_GROUP = ("points=[];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=13;fontStyle=1;container=1;"
             "pointerEvents=0;collapsible=0;recursiveResize=0;shape=mxgraph.aws4.group;verticalAlign=top;align=left;spacingLeft=30;")
AWS_ICON = ("sketch=0;outlineConnect=0;fontColor=#232F3E;strokeColor=#ffffff;verticalLabelPosition=bottom;verticalAlign=top;"
            "align=center;html=1;fontSize=12;aspect=fixed;shape=mxgraph.aws4.resourceIcon;")
GCP_ICON = ("sketch=0;html=1;verticalAlign=top;labelPosition=center;verticalLabelPosition=bottom;align=center;fontSize=12;"
            "aspect=fixed;pointerEvents=1;fillColor=#4285f4;")

GCP_IMG = "sketch=0;html=1;verticalAlign=top;verticalLabelPosition=bottom;align=center;fontSize=12;shape=image;aspect=fixed;imageAspect=0;"
GCP_DNS = "image=data:image/svg+xml,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHhtbG5zOnY9Imh0dHBzOi8vdmVjdGEuaW8vbmFubyIgd2lkdGg9IjIwIiBoZWlnaHQ9IjIwIiB2aWV3Qm94PSIwIDAgMjAgMjAiPiYjeGE7CTxzdHlsZSB0eXBlPSJ0ZXh0L2NzcyI+JiN4YTsJLnN0MHtmaWxsOiM0Mjg1ZjQ7fSYjeGE7CS5zdDF7ZmlsbDojNjY5ZGY2O30mI3hhOwkuc3Qye2ZpbGw6I2FlY2JmYTt9JiN4YTsJLnN0M3tmaWxsOiNmZmY7fSYjeGE7CTwvc3R5bGU+JiN4YTsJPHBhdGggY2xhc3M9InN0MCIgZD0iTTkgNmgydjEwSDl6Ii8+JiN4YTsJPHBhdGggY2xhc3M9InN0MSIgZD0iTTIwIDE3SDB2MmgyMHoiLz4mI3hhOwk8cGF0aCBjbGFzcz0ic3QyIiBkPSJNMTIgMTZIOHY0aDR6TTAgMGgyMHY2SDB6Ii8+JiN4YTsJPHBhdGggY2xhc3M9InN0MSIgZD0iTTEwIDBoMTB2NkgxMHoiLz4mI3hhOwk8cGF0aCBjbGFzcz0ic3QzIiBkPSJNMiAyaDJ2MkgyeiIvPiYjeGE7CTxwYXRoIGNsYXNzPSJzdDIiIGQ9Ik0wIDhoMjB2NkgweiIvPiYjeGE7CTxwYXRoIGNsYXNzPSJzdDEiIGQ9Ik0xMCA4aDEwdjZIMTB6Ii8+JiN4YTsJPHBhdGggY2xhc3M9InN0MyIgZD0iTTIgMTBoMnYySDJ6Ii8+JiN4YTs8L3N2Zz4=;"
GCP_SM = "image=data:image/svg+xml,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIGlkPSJzdmc1MzkzNyIgdmVyc2lvbj0iMS4xIiB2aWV3Qm94PSIwIDAgMTc1LjE2MDY0NDUzMTI1IDEwNC4yNzczNTEzNzkzOTQ1MyIgaGVpZ2h0PSIxMDQuMjc3MzUxMzc5Mzk0NTMiIHdpZHRoPSIxNzUuMTYwNjQ0NTMxMjUiPiYjeGE7CTxzdHlsZSB0eXBlPSJ0ZXh0L2NzcyI+CS5zdDB7ZmlsbDojNDI4NWY0O308L3N0eWxlPgkmI3hhOyAgPHBhdGggY2xhc3M9InN0MCIgZD0ibSAxMjguNTY5MSwzNC4xMTUyMzYgdiAxMi45Nzg1MTYgbCAtMTIuMzM3ODksLTQuMzgwODYgLTIuNTA5NzcsNy4wNjgzNiAxMi41NDEwMiw0LjQ1MzEyNSAtOC41NjA1NSwxMS40MzE2NCA2LjAwMTk2LDQuNDk2MDk0IDguNTk5NjEsLTExLjQ4MDQ2OSA4LjQ5NDE0LDExLjQ2NDg0NCA2LjAyNzM0LC00LjQ2NDg0NCAtOC40NzI2NiwtMTEuNDMzNTkzIDEyLjY0MDYzLC00LjQ2Njc5NyAtMi41LC03LjA3MDMxMyAtMTIuNDIzODMsNC4zOTA2MjUgViAzNC4xMTUyMzYgWiBtIC00NC43NzY4NzIsMCB2IDEyLjk3ODUxNiBsIC0xMi4zMzc4OTEsLTQuMzgwODYgLTIuNTA5NzY1LDcuMDY4MzYgMTIuNTQxMDE1LDQuNDUzMTI1IC04LjU2MDU0NywxMS40MzE2NCA2LjAwMTk1Myw0LjQ5NjA5NCA4LjU5OTYxLC0xMS40ODA0NjkgOC40OTQxNCwxMS40NjQ4NDQgNi4wMjczNDcsLTQuNDY0ODQ0IC04LjQ3MjY1OSwtMTEuNDMzNTkzIDEyLjY0MDYyOSwtNC40NjY3OTcgLTIuNSwtNy4wNzAzMTMgLTEyLjQyMzgzMiw0LjM5MDYyNSBWIDM0LjExNTIzNiBaIG0gLTQ0Ljc3Njg1LDAgdiAxMi45Nzg1MTYgbCAtMTIuMzM3ODkxLC00LjM4MDg2IC0yLjUwOTc2NSw3LjA2ODM2IDEyLjU0MTAxNSw0LjQ1MzEyNSAtOC41NjA1NDcsMTEuNDMxNjQgNi4wMDE5NTMsNC40OTYwOTQgOC41OTk2MSwtMTEuNDgwNDY5IDguNDk0MTQsMTEuNDY0ODQ0IDYuMDI3MzQ0LC00LjQ2NDg0NCAtOC40NzI2NTYsLTExLjQzMzU5MyAxMi42NDA2MjUsLTQuNDY2Nzk3IC0yLjUsLTcuMDcwMzEzIC0xMi40MjM4MjgsNC4zOTA2MjUgViAzNC4xMTUyMzYgWiBNIDE3NS4xNjA2NCwxMGUtNyBWIDEwNC4yNzczNCBoIC0zNy4yNzY4MiBjIC0xLjIwODU3LDAgLTIuMDAyNDgsLTAuNjIzNTQgLTIuMDAyNDgsLTEuODY2MzQgdiAtOS45MjcyMzggYyAwLC0xLjE0ODI1IDAuNzE1OTYsLTEuNzA2NDIgMi4wMDI0OCwtMS43MDY0MiBoIDIzLjc3NjgyIFYgMTMuNSBoIC0yMy45NDQ5OCBjIC0xLjQwODU1LDAgLTEuOTUxNTEsLTAuNzUyMzE3IC0xLjk1MTUxLC0yLjA3NDQ4MiBWIDEuODQyNzI2IGMgMCwtMS4yNjU5NzEgMC42OTgwOCwtMS44NDI3MjUgMS45NTE1MSwtMS44NDI3MjUgeiBNIDAsMCB2IDEwNC4yNzczNSBoIDM3LjI3NjgxNCBjIDEuMjA4NTcxLDAgMi4wMDI0ODMsLTAuNjIzNTQgMi4wMDI0ODMsLTEuODY2MzQgdiAtOS45MjcyMzggYyAwLC0xLjE0ODI1IC0wLjcxNTk1NywtMS43MDY0MiAtMi4wMDI0ODMsLTEuNzA2NDIgSCAxMy41IFYgMTMuNDk5OTk5IGggMjMuOTQ0OTczIGMgMS40MDg1NTIsMCAxLjk1MTUxMSwtMC43NTIzMTcgMS45NTE1MTEsLTIuMDc0NDgyIFYgMS44NDI3MjUgQyAzOS4zOTY0ODQsMC41NzY3NTQgMzguNjk4NDEsMCAzNy40NDQ5NzMsMCBaIi8+JiN4YTs8L3N2Zz4=;"


class Page:
    def __init__(self, name):
        self.name, self.cells, self.n = name, [], 0

    def _id(self):
        self.n += 1
        return f"{self.name[:3].lower()}{self.n}"

    def v(self, label, x, y, w, h, style, parent="1"):
        i = self._id()
        self.cells.append(f'<mxCell id="{i}" value="{escape(label, {chr(34): "&quot;"})}" style="{style}" vertex="1" parent="{parent}">'
                          f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return i

    def box(self, label, x, y, status, parent="1", w=170, h=50, db=False):
        return self.v(label, x, y, w, h, (DB if db else BOX) + COLORS[status], parent)


    def group(self, label, x, y, w, h, fill, stroke, parent="1", dashed=False):
        return self.v(label, x, y, w, h, GROUP + f"fillColor={fill};strokeColor={stroke};" + ("dashed=1;" if dashed else ""), parent)

    def e(self, s, t, label="", style=EDGE, parent="1"):
        i = self._id()
        self.cells.append(f'<mxCell id="{i}" value="{escape(label)}" style="{style}" edge="1" parent="{parent}" source="{s}" target="{t}">'
                          f'<mxGeometry relative="1" as="geometry"/></mxCell>')

    def title(self, text, sub):
        self.v(f"<b>{text}</b><br><font style='font-size:12px'>{sub}</font>", 40, 0, 1000, 44,
               "text;html=1;fontSize=20;align=left;verticalAlign=top;")

    def legend(self, y):
        for k, (lab, st) in enumerate([("Done", "done"), ("In progress", "now"), ("Planned", "planned")]):
            self.v(lab, 40 + k * 100, y, 90, 26, "rounded=1;html=1;fontSize=12;" + COLORS[st])
        self.v("Solid arrow: request path. Dashed: replication, async or control.", 350, y, 500, 26,
               "text;html=1;fontSize=12;align=left;verticalAlign=middle;")

    def xml(self):
        return (f'<diagram name="{self.name}" id="{self.name.lower().replace(" ", "-")}"><mxGraphModel adaptiveColors="auto">'
                f'<root><mxCell id="0"/><mxCell id="1" parent="0"/>{"".join(self.cells)}</root></mxGraphModel></diagram>')


S = STATUS


def layered():
    p = Page("Layers")
    p.title("Layered architecture", "Each layer calls the one below. The same layers hold in the local env, on AWS and on GCP.")
    rows = [
        ("1 Users", "#F7F8FA", [("Developers<br><small>browser, git over HTTPS</small>", "target"), ("CI jobs<br><small>run by GitLab Runner</small>", "runner")]),
        ("2 Edge", "#F6F9FF", [("DNS and TLS<br><small>nip.io and self signed in local env</small>", "gateway"), ("Load balancer<br><small>host ports in local env</small>", "ports"), ("Gateway API<br><small>Envoy Gateway</small>", "gateway")]),
        ("3 Application", "#FFF7F2", [("GitLab webservice<br><small>UI and API</small>", "gitlab"), ("Sidekiq<br><small>background jobs</small>", "gitlab"), ("Gitaly<br><small>Git storage</small>", "gitlab"), ("GitLab Runner", "runner")]),
        ("4 Platform", "#F3FAF5", [("Kubernetes<br><small>kind / EKS / GKE</small>", "kind"), ("metrics-server", "metrics"), ("CloudNativePG operator", "cnpg"), ("Helm releases", "metrics")]),
        ("5 Data", "#FFFAF0", [("PostgreSQL<br><small>gitlab-db</small>", "db"), ("Redis<br><small>cache, queues</small>", "redis"), ("Object storage<br><small>artifacts, uploads</small>", "obj")]),
        ("6 Foundation", "#FEF6F6", [("Network<br><small>Docker / VPC</small>", "kind"), ("Identity and secrets", "secrets"), ("OpenTofu + Terragrunt", "kind"), ("Quality gates<br><small>pre-commit, CI</small>", "kind")]),
    ]
    ids = {}
    for r, (name, tint, items) in enumerate(rows):
        lane = p.v(name, 40, 60 + r * 110, 1000, 100, f"swimlane;horizontal=0;startSize=110;html=1;fontSize=14;fontStyle=1;fillColor={tint};strokeColor=#D5DAE1;")
        for c, (lab, key) in enumerate(items):
            ids[(r, c)] = p.box(lab, 130 + c * 215, 25, S[key], lane, w=190, h=50, db=(r == 4))
    p.legend(735)
    return p


def local():
    p = Page("Local")
    p.title("Local env: kind in Docker", "Everything runs in Docker. Only ports 80, 443 and the API port reach the local env host.")
    host = p.group("Local env (host machine)", 40, 60, 1000, 640, "#FAFAFA", "#5A626E")
    br = p.box("Browser<br><small>gitlab.127.0.0.1.nip.io</small>", 20, 40, "target", host, w=180)
    cli = p.box("kubectl, OpenTofu<br><small>127.0.0.1:62373</small>", 20, 130, "done", host, w=180)
    dk = p.group("Docker", 230, 30, 750, 590, "#F6F9FF", "#2563EB", host)
    kind = p.group("kind cluster lab-dev  (pod network 10.244.0.0/16, services 10.96.0.0/12)", 15, 30, 720, 545, "#FFFFFF", "#2563EB", dk, dashed=True)
    cp = p.box("Control plane node<br><small>API server :6443, hostPort 80, 443</small>", 15, 35, S["ports"], kind, w=230, h=50)
    p.box("Worker 1", 260, 35, S["kind"], kind, w=110, h=50)
    p.box("Worker 2", 385, 35, S["kind"], kind, w=110, h=50)
    p.v("Pods below run on either worker; the scheduler decides.", 510, 35, 200, 50, "text;html=1;fontSize=11;whiteSpace=wrap;fontColor=#5A626E;", kind)
    ks = p.group("ns kube-system", 15, 105, 160, 90, "#F7F8FA", "#B8C0CC", kind)
    ms = p.box("metrics-server", 10, 30, S["metrics"], ks, w=140, h=44)
    cs = p.group("ns cnpg-system", 15, 210, 160, 90, "#F7F8FA", "#B8C0CC", kind)
    op = p.box("CNPG operator", 10, 30, S["cnpg"], cs, w=140, h=44)
    gl = p.group("ns gitlab", 195, 105, 510, 425, "#F7F8FA", "#B8C0CC", kind)
    gw = p.box("Envoy Gateway<br><small>Gateway API</small>", 20, 30, S["gateway"], gl, w=150)
    web = p.box("webservice", 20, 120, S["gitlab"], gl, w=150)
    sk = p.box("Sidekiq", 185, 120, S["gitlab"], gl, w=140)
    gy = p.box("Gitaly", 340, 120, S["gitlab"], gl, w=150)
    rw = p.box("Service gitlab-db-rw<br><small>:5432, follows primary</small>", 20, 215, S["db"], gl, w=150)
    d1 = p.box("gitlab-db-1<br><small>primary</small>", 20, 320, S["db"], gl, w=150, h=60, db=True)
    d2 = p.box("gitlab-db-2<br><small>replica</small>", 185, 320, S["db"], gl, w=140, h=60, db=True)
    rd = p.box("Valkey", 340, 215, S["redis"], gl, w=150, h=60, db=True)
    ob = p.box("S3 compatible store", 340, 320, S["obj"], gl, w=150, h=60, db=True)
    rn = p.group("ns gitlab-runner", 15, 315, 160, 90, "#F7F8FA", "#B8C0CC", kind)
    run = p.box("Runner", 10, 30, S["runner"], rn, w=140, h=44)
    p.e(br, cp, "HTTPS :443")
    p.e(cli, cp, "API :6443", ASYNC)
    p.e(cp, gw)
    p.e(gw, web)
    p.e(web, rw, "SQL")
    p.e(rw, d1)
    p.e(d1, d2, "streaming replication", ASYNC)
    p.e(web, gy)
    p.e(sk, rd)
    p.e(op, d1, "manages", ASYNC)
    p.e(run, web, "polls jobs")
    p.e(ms, cp, "reads kubelets", ASYNC)
    p.legend(715)
    return p


def aws():
    p = Page("AWS")
    p.title("AWS target (G10): eu-central-1", "Same GitLab chart. Data moves to managed services in private subnets.")
    users = p.v("Developers", 40, 255, 60, 60, "shape=mxgraph.aws4.users;fillColor=#232F3E;strokeColor=none;verticalLabelPosition=bottom;verticalAlign=top;html=1;fontSize=12;aspect=fixed;")
    r53 = p.v("Route 53<br>ACM certificate", 46, 420, 48, 48, AWS_ICON + "fillColor=#8C4FFF;resIcon=mxgraph.aws4.route_53;")
    cloud = p.v("AWS Cloud", 160, 60, 880, 650, AWS_GROUP + "grIcon=mxgraph.aws4.group_aws_cloud_alt;strokeColor=#232F3E;fillColor=none;fontColor=#232F3E;")
    reg = p.v("Region eu-central-1", 20, 40, 840, 595, AWS_GROUP + "grIcon=mxgraph.aws4.group_region;strokeColor=#00A4A6;fillColor=none;fontColor=#147EBA;dashed=1;", cloud)
    vpc = p.v("VPC 10.0.0.0/16", 40, 40, 600, 540, AWS_GROUP + "grIcon=mxgraph.aws4.group_vpc2;strokeColor=#8C4FFF;fillColor=none;fontColor=#8C4FFF;", reg)
    igw = p.v("Internet<br>gateway", -24, 131, 48, 48, AWS_ICON + "fillColor=#8C4FFF;resIcon=mxgraph.aws4.internet_gateway;", vpc)
    tiers = [("Public subnets", "group_public_subnet", "#7AA116", "#F2F6E8"),
             ("Private app subnets", "group_private_subnet", "#00A4A6", "#E6F6F7"),
             ("Private data subnets", "group_private_subnet", "#00A4A6", "#E6F6F7")]
    sub = {}
    for az in range(2):
        a = p.v(f"Availability zone {'a' if az == 0 else 'b'}", 40 + az * 280, 50, 270, 470,
                GROUP + "fillColor=none;strokeColor=#147EBA;dashed=1;fontStyle=0;fontColor=#147EBA;", vpc)
        for t, (lab, gi, st, fi) in enumerate(tiers):
            sub[(az, t)] = p.v(lab, 10, 30 + t * 145, 250, 130, AWS_GROUP + f"grIcon=mxgraph.aws4.{gi};strokeColor={st};fillColor={fi};fontColor={st};fontStyle=0;fontSize=12;", a)
    plain = AWS_ICON.replace("shape=mxgraph.aws4.resourceIcon;", "") + "fillColor=#8C4FFF;strokeColor=none;"
    nlb = p.v("Network Load Balancer", 101, 40, 48, 48, plain + "shape=mxgraph.aws4.network_load_balancer;", sub[(0, 0)])
    p.v("NAT gateway", 101, 40, 48, 48, plain + "shape=mxgraph.aws4.nat_gateway;", sub[(1, 0)])
    eks = [p.box("EKS nodes<br><small>Envoy, GitLab, Runner pods</small>", 25, 40, "target", sub[(az, 1)], w=200, h=56) for az in range(2)]
    ec = p.box("ElastiCache<br><small>primary</small>", 15, 38, "target", sub[(0, 2)], w=105, h=66, db=True)
    rds = p.box("RDS PostgreSQL<br><small>primary</small>", 130, 38, "target", sub[(0, 2)], w=105, h=66, db=True)
    rds2 = p.box("RDS<br><small>standby</small>", 15, 38, "target", sub[(1, 2)], w=105, h=66, db=True)
    p.box("ElastiCache<br><small>replica</small>", 130, 38, "target", sub[(1, 2)], w=105, h=66, db=True)
    cp = p.v("EKS control plane<br>(AWS managed)", 715, 60, 48, 48, AWS_ICON + "fillColor=#ED7100;resIcon=mxgraph.aws4.eks;", reg)
    s3 = p.v("S3 buckets<br>(gateway endpoint)", 715, 200, 48, 48, AWS_ICON + "fillColor=#7AA116;resIcon=mxgraph.aws4.s3;", reg)
    sm = p.v("Secrets Manager", 715, 340, 48, 48, AWS_ICON + "fillColor=#DD344C;resIcon=mxgraph.aws4.secrets_manager;", reg)
    p.v("IAM, EKS Pod Identity", 715, 470, 48, 48, AWS_ICON + "fillColor=#DD344C;resIcon=mxgraph.aws4.identity_and_access_management;", reg)
    p.e(users, r53, "DNS")
    p.e(users, igw, "HTTPS :443")
    p.e(igw, nlb)
    p.e(nlb, eks[0])
    p.e(eks[0], rds, "SQL", EDGE + "exitX=0.75;exitY=1;entryX=0.5;entryY=0;")
    p.e(eks[0], ec, "Redis", EDGE + "exitX=0.25;exitY=1;entryX=0.5;entryY=0;")
    p.e(rds, rds2, "sync", ASYNC)
    p.e(eks[1], s3, "objects", ASYNC + "exitX=1;exitY=0.3;")
    p.e(eks[1], sm, "secrets", ASYNC + "exitX=1;exitY=0.7;")
    p.e(cp, eks[1], "manages", ASYNC + "exitX=0;exitY=0.5;entryX=0.8;entryY=0;")
    p.v("All boxes here are the G10 target; nothing is built yet.", 40, 725, 600, 26, "text;html=1;fontSize=12;align=left;")
    return p


def gcp():
    p = Page("GCP")
    p.title("GCP target (G10): europe-west3", "Same GitLab chart. Managed data services reached over private IP.")
    users = p.v("Developers", 40, 80, 60, 60, "shape=mxgraph.aws4.users;fillColor=#5A626E;strokeColor=none;verticalLabelPosition=bottom;verticalAlign=top;html=1;fontSize=12;aspect=fixed;")
    dns = p.v("Cloud DNS", 46, 230, 48, 48, GCP_IMG + GCP_DNS)
    gc = p.group("Google Cloud", 160, 60, 880, 650, "none", "#4285F4")
    proj = p.group("Project gitlab-lab", 20, 35, 840, 600, "#F8FAFF", "#4285F4", gc, dashed=True)
    lb = p.box("External Application Load Balancer<br><small>Certificate Manager TLS, NEG to pods</small>", 20, 40, "target", proj, w=250, h=56)
    vpc = p.group("VPC gitlab-vpc", 20, 120, 600, 450, "#FFFFFF", "#5A626E", proj)
    reg = p.group("Region europe-west3, subnet 10.10.0.0/20", 15, 30, 570, 190, "#F7F8FA", "#B8C0CC", vpc, dashed=True)
    p.box("Cloud NAT + Cloud Router<br><small>outbound only</small>", 330, 30, "target", reg, w=220, h=50)
    gke = p.box("GKE regional cluster<br><small>nodes in zones a, b, c; Envoy, GitLab, Runner pods</small>", 20, 100, "target", reg, w=530, h=66)
    psa = p.group("Google managed services, private service access 10.20.0.0/16", 15, 260, 570, 160, "#F7F8FA", "#B8C0CC", vpc, dashed=True)
    sql = p.box("Cloud SQL PostgreSQL<br><small>HA: primary + standby</small>", 20, 50, "target", psa, w=250, h=70, db=True)
    mem = p.box("Memorystore<br><small>Redis or Valkey</small>", 300, 50, "target", psa, w=250, h=70, db=True)
    gcs = p.v("Cloud Storage buckets", 700, 250, 48, 48, GCP_ICON + "shape=mxgraph.gcp3.cloud_storage;", proj)
    sm = p.v("Secret Manager", 700, 370, 48, 48, GCP_IMG + GCP_SM, proj)
    p.v("Workload Identity: pods use service accounts, no keys", 650, 470, 170, 50, "text;html=1;fontSize=12;whiteSpace=wrap;", proj)
    p.e(users, dns, "DNS")
    p.e(users, lb, "HTTPS :443")
    p.e(lb, gke, "", EDGE + "exitX=0.5;exitY=1;entryX=0.24;entryY=0;")
    p.e(gke, sql, "SQL :5432", EDGE + "exitX=0.25;exitY=1;entryX=0.5;entryY=0;")
    p.e(gke, mem, "Redis :6379", EDGE + "exitX=0.79;exitY=1;entryX=0.5;entryY=0;")
    p.e(gke, gcs, "objects", ASYNC + "exitX=1;exitY=0.3;entryX=0;entryY=0.5;")
    p.e(gke, sm, "secrets", ASYNC + "exitX=1;exitY=0.7;entryX=0;entryY=0.5;")
    p.v("All boxes here are the G10 target; nothing is built yet.", 40, 725, 600, 26, "text;html=1;fontSize=12;align=left;")
    return p


out = Path(__file__).with_name("architecture.drawio")
old = out.read_text()
# The hand-drawn service map page is kept as it is in the file.
start = max(old.find('<diagram name="Target architecture"'), old.find('<diagram name="Service map"'))
service_map = old[start:old.index("</diagram>", start) + len("</diagram>")] if start >= 0 else ""
service_map = service_map.replace('name="Target architecture"', 'name="Service map"')
pages = [layered(), local(), aws(), gcp()]
out.write_text('<mxfile host="drawio">' + "".join(pg.xml() for pg in pages) + service_map + "</mxfile>\n")
print(f"wrote {out} with {len(pages) + bool(service_map)} pages")
