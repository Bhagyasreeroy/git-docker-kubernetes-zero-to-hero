# Your roadmap: from first commit to production

This is the whole course on one page, in the order I'd do it, with an honest time for every lab. Tick the boxes as you go.

**How to keep your progress:** fork the repository, open this file in your fork on GitHub and edit it. Change `- [ ]` to `- [x]` for each lab you finish, and commit. Your fork becomes your learning log, and anyone you show it to (a recruiter, a mentor) can see exactly what you've done.

| Track | Labs | Time for the labs | Set up first |
|---|---|---|---|
| [Track 0 · Git](git/README.md) | 8 | about 7 h | [Step 1 (Git only)](00-setup/README.md#step-1-git-for-track-0) |
| [Track 1 · Docker](docker/README.md) | 12 | about 11 h | [Step 2 (+ Docker)](00-setup/README.md#step-2-docker-for-track-1) |
| [Track 2 · Kubernetes](kubernetes/README.md) | 21 | about 20 h | [Step 3 (+ a cluster)](00-setup/README.md#step-3-a-kubernetes-cluster-for-track-2) |
| [Track 3 · CI/CD & Observability](cicd-observability/README.md) | 10 | about 11 h | [Step 4 (+ Helm)](00-setup/README.md#step-4-helm-for-tracks-3-and-4) |
| [Track 4 · Cloud-Native DevOps & IaC](cloud-native-ops/README.md) | 7 | about 6 h | [Step 4 (+ Helm)](00-setup/README.md#step-4-helm-for-tracks-3-and-4) |

That's about **55 hours of labs**. With the break-and-fix practice and the eight projects, plan on roughly **80 to 90 hours** in total.

**What pace works?** About 5 hours a week gets you through everything in four to five months. If you only have a weekend, do the Git track on Saturday and the first half of Docker on Sunday. Either way, don't rush the foundations labs (G00, D00, K00, C00, O00). Everything after them goes faster because of them.

**If you get stuck,** that's part of it. Read the hints, and look at the hidden answer only after a real attempt. If a lab itself is wrong, [open an issue](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/issues/new/choose) so I can fix it for the next person.

## Track 0 · Git
About 7 hours of labs · set up: [Step 1 (Git only)](00-setup/README.md#step-1-git-for-track-0)

- [ ] [G00 · Git Foundations: Why Every Change Starts with Git](git/00-foundations/README.md) · 60–90m
- [ ] [G01 · Day 1 at Vidyarthi Bhavan: Your First Repository](git/01-first-repo/README.md) · 40m
- [ ] [G02 · Time Travel & Undo: "Who Set Benne Dosa to ₹1?"](git/02-time-travel-undo/README.md) · 50m
- [ ] [G03 · Branches: Build the Cold Coffee Feature Without Breaking Anything](git/03-branches/README.md) · 40m
- [ ] [G04 · Teamwork: Push, Pull, and the Rejected Push](git/04-teamwork-remote/README.md) · 50m
- [ ] [G05 · Merge Conflicts: the Ghee Roast Dosa Price War 🥞⚔️](git/05-merge-conflicts/README.md) · 40m
- [ ] [G06 · Pull Requests & Code Review: How Teams Really Merge](git/06-pull-requests/README.md) · 60m
- [ ] [G07 · Release Day & the Friday Incident 🚨](git/07-release-and-incident/README.md) · 50m
- [ ] Practice: [10 Git break-and-fix scenarios](git/troubleshooting/README.md) · 1–2h

## Track 1 · Docker
About 11 hours of labs · set up: [Step 2 (+ Docker)](00-setup/README.md#step-2-docker-for-track-1)

- [ ] [D00 · Docker Foundations: Why Containers Exist and How Docker Really Works](docker/00-foundations/README.md) · 2.5–3 h
- [ ] [D01 · First Steps, and the Image Arcade 🕹️](docker/01-first-steps/README.md) · 30–60m
- [ ] [D02 · Images & the Container Lifecycle](docker/02-images-containers-lifecycle/README.md) · 40m
- [ ] [D03 · Meet the Showdown: ports, logs, exec, inspect](docker/03-inside-containers/README.md) · 45m
- [ ] [D04 · Your First Dockerfile: Package the Showdown Yourself](docker/04-first-dockerfile/README.md) · 45m
- [ ] [D05 · Production-Grade Dockerfiles](docker/05-production-dockerfiles/README.md) · 60m
- [ ] [D06 · Volumes & Persistent Data](docker/06-volumes/README.md) · 40m
- [ ] [D07 · Container Networking: Wiring Up Three Tiers](docker/07-networking/README.md) · 45m
- [ ] [D08 · Docker Compose: the Whole Showdown in One Command](docker/08-compose/README.md) · 50m
- [ ] [D09 · Health Checks & Restart Policies](docker/09-health-restart/README.md) · 35m
- [ ] [D10 · Registries, Tags & Image Distribution](docker/10-registry-tags/README.md) · 35m
- [ ] [D11 · Resource Limits & Container Security](docker/11-limits-security/README.md) · 45m
- [ ] Practice: [15 Docker break-and-fix scenarios](docker/scenarios/README.md) · 3–4h

## Track 2 · Kubernetes
About 20 hours of labs · set up: [Step 3 (+ a cluster)](00-setup/README.md#step-3-a-kubernetes-cluster-for-track-2)

- [ ] [K00 · Kubernetes Foundations: Why Orchestration Exists and How Kubernetes Thinks](kubernetes/00-foundations/README.md) · 2.5–3 h
- [ ] [K01 · Tour of a Kubernetes Cluster](kubernetes/01-cluster-tour/README.md) · 50m
- [ ] [K02 · Pods: the Smallest Deployable Unit](kubernetes/02-pods/README.md) · 50m
- [ ] [K03 · Namespaces, Labels & Selectors](kubernetes/03-namespaces-labels/README.md) · 30m
- [ ] [K04 · Deployments: Self-Healing You Can *See*](kubernetes/04-deployments/README.md) · 45m
- [ ] [K05 · Services & DNS: Stable Names for Changing Pods](kubernetes/05-services/README.md) · 50m
- [ ] [K06 · Rolling Updates: "One More Thing…" 🦄](kubernetes/06-rollouts/README.md) · 50m
- [ ] [K07 · ConfigMaps & Secrets: Change Tonight's Poll Without Rebuilding](kubernetes/07-config-secrets/README.md) · 45m
- [ ] [K08 · Health Probes: Startup, Liveness, Readiness](kubernetes/08-probes/README.md) · 50m
- [ ] [K09 · Resources, QoS & Quotas](kubernetes/09-resources-qos/README.md) · 50m
- [ ] [K10 · Storage & StatefulSets](kubernetes/10-storage-statefulsets/README.md) · 50m
- [ ] [K11 · Jobs & CronJobs](kubernetes/11-jobs-cronjobs/README.md) · 30m
- [ ] [K12 · Gateway API: Canary Releases You Can Watch 🦄](kubernetes/12-gateway-ingress/README.md) · 60m
- [ ] [K13 · Autoscaling with the HorizontalPodAutoscaler](kubernetes/13-autoscaling/README.md) · 40m
- [ ] [K14 · RBAC & ServiceAccounts: Who Can Do What](kubernetes/14-rbac/README.md) · 40m
- [ ] [K15 · Network Policies: a Firewall Between Pods](kubernetes/15-network-policies/README.md) · 40m
- [ ] [K16 · Pod Security: securityContext & Pod Security Standards](kubernetes/16-pod-security/README.md) · 40m
- [ ] [K17 · Scheduling & Availability: Where Pods Run, and Staying Up During Maintenance](kubernetes/17-scheduling/README.md) · 60m
- [ ] [K18 · 🏆 Capstone: The Showdown Goes to Production](kubernetes/18-capstone/README.md) · 90–120m
- [ ] [K19 · See Everything: Helm, Prometheus & Grafana](kubernetes/19-observability/README.md) · 60m
- [ ] [K20 · Build Real Things: Two Projects, 30 Minutes Each](kubernetes/20-projects/README.md) · 70m
- [ ] Practice: [30 Kubernetes scenarios + 30 exercises](kubernetes/scenarios/README.md) · 2h + exercises
- [ ] Project: [Canteen Rush](kubernetes/projects/canteen-rush/README.md) · 2.5h
- [ ] Project: [Canteen Rush, Packaged (Helm)](kubernetes/projects/canteen-helm/README.md) · 2.5h

## Track 3 · CI/CD & Observability
About 11 hours of labs · set up: [Step 4 (+ Helm)](00-setup/README.md#step-4-helm-for-tracks-3-and-4)

- [ ] [C00 · Foundations: Why Pipelines, Why Observability](cicd-observability/C00-foundations/README.md) · 90m
- [ ] [C01 · Git-based CI: GitHub Actions and GitLab CI](cicd-observability/C01-git-based-ci/README.md) · 60m
- [ ] [C02 · Jenkins Architecture and Pipeline as Code](cicd-observability/C02-jenkins-pipelines/README.md) · 75m
- [ ] [C03 · Job DSL and Dynamic Pipelines](cicd-observability/C03-job-dsl-dynamic/README.md) · 45m
- [ ] [C04 · Artifacts, Secrets and Pipeline Security](cicd-observability/C04-artifacts-secrets-security/README.md) · 60m
- [ ] [C05 · Container Image Builds and Deployment Strategies](cicd-observability/C05-images-and-deployment/README.md) · 75m
- [ ] [C06 · Metrics and Prometheus](cicd-observability/C06-prometheus/README.md) · 60m
- [ ] [C07 · Alerting with Alertmanager, and Grafana Dashboards](cicd-observability/C07-alerting-grafana/README.md) · 60m
- [ ] [C08 · Centralized Logging (Loki) and Traces (Jaeger)](cicd-observability/C08-logs-and-traces/README.md) · 50m
- [ ] [C09 · SLIs, SLOs, SLAs and Incident Response](cicd-observability/C09-slo-incident-response/README.md) · 75m
- [ ] Project: [🏁 Ship It](cicd-observability/projects/ship-it/README.md) · 2–3h
- [ ] Project: [🏁 See Everything](cicd-observability/projects/see-everything/README.md) · 2h

## Track 4 · Cloud-Native DevOps & IaC
About 6 hours of labs · set up: [Step 4 (+ Helm)](00-setup/README.md#step-4-helm-for-tracks-3-and-4)

- [ ] [O00 · Foundations: why we build infrastructure from code](cloud-native-ops/O00-foundations/README.md) · 40m
- [ ] [O01 · Terraform: your first blueprint](cloud-native-ops/O01-terraform-first-steps/README.md) · 40m
- [ ] [O02 · State, modules and environments](cloud-native-ops/O02-state-modules-environments/README.md) · 60m
- [ ] [O03 · Infrastructure in the pipeline: plan, policy, approve, apply](cloud-native-ops/O03-iac-in-cicd/README.md) · 60m
- [ ] [O04 · Scale, balance, survive](cloud-native-ops/O04-scale-balance-survive/README.md) · 60m
- [ ] [O05 · Backup, security, cost and measurement](cloud-native-ops/O05-backup-security-cost/README.md) · 75m
- [ ] [O06 · Managed Kubernetes: the same cluster, someone else runs the control plane](cloud-native-ops/O06-managed-kubernetes/README.md) · 30m
- [ ] Project: [🏁 Infra Factory](cloud-native-ops/projects/infra-factory/README.md) · 3h
- [ ] Project: [🏁 Production Ready](cloud-native-ops/projects/production-ready/README.md) · 2.5h

## When you've ticked every box
You'll have built, broken and fixed more real systems than many people with a year of experience have. Here's what to do with that:

- **Put the projects on your GitHub**, each with a short README that says what you built and what you'd do differently next time. The project guides tell you what to include.
- **Write about one incident you fixed**, in your own words: what broke, how you found it, and how you'd stop it happening again. That's the story interviewers remember.
- **Teach one lab to someone else.** You'll find out what you really understood. [SHOWTIME](SHOWTIME.md) shows how I run it live.
- **Keep going** with 35 more Kubernetes incidents in [troubleshoot-kubernetes-like-a-pro](https://github.com/vellankikoti/troubleshoot-kubernetes-like-a-pro).
