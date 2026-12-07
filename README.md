# Git, Docker & Kubernetes: Zero to Hero 🌿 🐳 ☸️

**A free, hands-on DevOps course. You start with your first `git commit` and finish running an app on Kubernetes that heals itself, scales itself and survives a room full of people voting on it from their phones.**

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Website](https://img.shields.io/badge/read%20it%20as%20a-website-indigo.svg)](https://vellankikoti.github.io/git-docker-kubernetes-zero-to-hero/)
[![GitHub stars](https://img.shields.io/github/stars/vellankikoti/git-docker-kubernetes-zero-to-hero?style=social)](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/vellankikoti/git-docker-kubernetes-zero-to-hero)](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/commits/main)
[![Kubernetes scenarios](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/actions/workflows/scenarios-ci.yml/badge.svg)](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/actions/workflows/scenarios-ci.yml)
[![Docs and scripts](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/actions/workflows/docs-ci.yml/badge.svg)](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/actions/workflows/docs-ci.yml)
[![Assessment CI](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/actions/workflows/assessment-ci.yml/badge.svg)](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/actions/workflows/assessment-ci.yml)
[![Cloud-native ops CI](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/actions/workflows/cloud-native-ops-ci.yml/badge.svg)](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/actions/workflows/cloud-native-ops-ci.yml)

Hi, I'm **[Koti Vellanki](https://www.linkedin.com/in/vellankikoti/)**, a DevOps engineer based in Bengaluru with more than 7 years of building and running production systems, and three of those years spent teaching and mentoring DevOps alongside the day job. I've run hands-on workshops at various conferences like EuroPython, PyCon Hong Kong and PyCon ES, spoken at multiple Kubernetes Community Days, and I spend just as much time on the other side of the stage: organizing and volunteering conferences for PyCon India and PyCon JP, also with Bengaluru tech communities like [AAIF](https://luma.com/aaif-bengaluru), [Collabnix](https://www.meetup.com/collabnix/), [AWS UG Bengaluru](https://www.meetup.com/awsugblr/) and [BangPypers](https://www.meetup.com/bangpypers/).

Before we get into the labs, a huge thank you to **[Pradeep Gopalgowda](https://www.linkedin.com/in/pradeep-gopalgowda-59008a33/)** (DevSecOps Architect at IBM and Certified Kubernetes Administrator) for motivating me to actually see this through. I always have too many things on my plate, and most side projects hardly ever reach the finish line. It was his continuous push and encouragement that kept me going until I delivered this complete zero-to-one path covering Git, Docker, Kubernetes, Jenkins, Prometheus, Grafana, and the wider observability stack. If you enjoy practical DevSecOps, cloud-native automation, and container deep dives, check out his articles on [Medium](https://pradeep-sg406.medium.com/) and [DZone](https://dzone.com/users/4754081/prady04.html), or connect with him on [LinkedIn](https://www.linkedin.com/in/pradeep-gopalgowda-59008a33/).

This repo covers Git, Docker, Kubernetes, CI/CD (Jenkins, GitHub Actions, GitLab CI), monitoring (Prometheus, Grafana, Loki, Jaeger) and Terraform. It's the way I teach DevOps in a room, written down so you can do it on your own laptop.

Most tutorials I see stop at the happy path. You copy ten commands, they work, and the first real outage still feels like a foreign language. So in this course you break things on purpose. You delete Pods while people are voting, you push a typo that takes the whole room down, you leak a secret through a "masked" pipeline log, and then you fix it while you still remember what broke.

What's inside: 58 labs, 85 break-and-fix incidents and exercises, and 8 projects you can put on your CV. If you have never opened a terminal, that's fine. I wrote it for students, teachers, people switching careers and people who don't work in tech at all. Everything runs on **Docker Desktop**, **kind**, **minikube** or a free browser sandbox like **Killercoda**. You don't need a cloud account or a credit card.

**Rather read it as a website, with search?** It's here: **[vellankikoti.github.io/git-docker-kubernetes-zero-to-hero](https://vellankikoti.github.io/git-docker-kubernetes-zero-to-hero/)**

[![The course map: five tracks from Git to Docker, Kubernetes, CI/CD and observability, and cloud-native ops, with what each covers, the projects, and how the Showdown app grows from one container to a self-healing, autoscaling system](assets/course-map.png)](assets/course-map.png)

<sub>The whole course at a glance. Click the map to open it full size, or see the [lab-by-lab roadmap](ROADMAP.md).</sub>

A few things you'll actually do:

- Find out who changed the benne dosa price to ₹1 at Vidyarthi Bhavan, then use `git bisect` to catch the commit that broke the menu.
- Play Mario in your browser, served from a container you started a few seconds ago.
- Run a voting app that everyone in the room opens on their phone, and watch the votes land live.
- Delete every server and watch Kubernetes bring them back before anyone notices.
- Ship a new version while people are still voting, with zero failed requests.
- Break things 53 times on purpose and fix each one, plus 32 exercises where you dig for answers yourself.
- Push a commit through a pipeline, break production, and get the alert email before your users complain.

---

## Where should you start?
The [**roadmap**](ROADMAP.md) has the whole course on one page, with a checklist and an honest time for every lab. Or jump in where you are:

- **Never touched a terminal?** Do [Step 1 of setup](00-setup/README.md#step-1-git-for-track-0) (just Git, 5 minutes), then Git ([G00](git/00-foundations/README.md)), then [D00 Docker Foundations](docker/00-foundations/README.md). Each track starts with the *why*, told through stories and diagrams, before you type anything. After that I give you every command and explain what it does.
- **Used Docker a bit already?** Skip ahead to [D05 production Dockerfiles](docker/05-production-dockerfiles/README.md) or [Kubernetes K01](kubernetes/01-cluster-tour/README.md).
- **Know the basics but freeze when something breaks?** Go to the [Kubernetes scenarios](kubernetes/scenarios/README.md): 30 break-and-fix scenarios in six sections, plus 30 exercises. Each one shows you a diagram, asks you to guess what's wrong, then lets you find out with `kubectl`. A `./check.sh` tells you when you've got it.
- **Here for CI/CD and monitoring?** Go to [Track 3: CI/CD & Observability](cicd-observability/README.md). Ten labs and two projects (Jenkins with GitHub Actions or GitLab CI, then Prometheus, Alertmanager and Grafana), all on plain Docker Compose.
- **Here for Terraform and running things in production?** Go to [Track 4: Cloud-Native DevOps and Infrastructure as Code](cloud-native-ops/README.md). Seven short labs and two projects: build dev, staging and prod with Terraform and a pipeline, then get the app ready for a real rush. It all runs on the cluster you already have.
- **Teaching this to a class?** Read [SHOWTIME.md](SHOWTIME.md). It's my run-of-show for a live session: timings, what I say, and the moments where the room usually reacts.

## The app you'll use everywhere: *The Showdown*
Every lab uses the same small app, a **live Cats vs Dogs voting page** ([`apps/`](apps/)). I picked one app on purpose. When you already know what it should look like, you notice the moment something is off.

| What you see in the browser | What it teaches |
|---|---|
| **"Served by"** card | which container or Pod answered: load balancing, made visible |
| **Pod wall** of coloured tiles | scaling, self-healing, rolling updates, all live |
| **💥 Crash this server** button | chaos engineering; restart policies and Kubernetes self-healing |
| **Live health** counter (OK / failed) | proof of zero-downtime deployments |
| **Storage badge**: memory vs Redis | why state must live outside containers |
| **"One more thing…"** banner | new versions and config changes rolling out |

![The Showdown in a browser: Cats vs Dogs vote counts, a "served by" card showing which container answered, a live health counter, a "Crash this server" button, and the Pod wall](assets/showdown.png)

<sub>What you'll see in D03, running in one container. The yellow badge warns that the votes live in the container's memory, which is the problem you fix in D06. Later the "served by" card and the Pod wall fill up with many containers, and then many Pods.</sub>

It's about 250 lines of plain Python and one HTML page. There's no framework and no `pip install`, so nothing gets between you and Docker or Kubernetes.

## The tracks

### Track 0: Git ([overview](git/README.md)): where every change begins
| Lab | You will… | The moment it clicks |
|---|---|---|
| [G00](git/00-foundations/README.md) ⭐ | **foundations**: why version control, commits, branches, remotes, the team workflow (9 diagrams + quiz) | 🗺️ the "which undo do I need?" map |
| [G01](git/01-first-repo/README.md) | init, add, commit, log, diff | your first save point |
| [G02](git/02-time-travel-undo/README.md) | blame, revert, restore, amend, reflog | 😱 "who set benne dosa to ₹1?" |
| [G03](git/03-branches/README.md) | branches, fast-forward vs merge commit | files change as you switch branches |
| [G04](git/04-teamwork-remote/README.md) | remotes, push, pull, fetch | 💥 the rejected push |
| [G05](git/05-merge-conflicts/README.md) | resolving conflicts | 🥞⚔️ the ghee roast dosa price war |
| [G06](git/06-pull-requests/README.md) | pull requests, review, CI checks | 🤖 a robot catches the ₹2600 typo |
| [G07](git/07-release-and-incident/README.md) | tags, semver, bisect, hotfix | 🚨 find the guilty commit among many in seconds |
| [🔥 G-scenarios](git/troubleshooting/README.md) | **8 Git emergencies** | |


### Track 1: Docker ([overview](docker/README.md))
| Lab | You will… | The moment it clicks |
|---|---|---|
| [D00](docker/00-foundations/README.md) ⭐ | **foundations**: why containers exist, VM vs containers, Docker architecture, namespaces, cgroups, layers (12 diagrams + 50-question quiz) | 🤯 two Linux distros, one kernel |
| [D01](docker/01-first-steps/README.md) | install check, first containers, **Image Arcade** | 🍄 Mario in your browser in one command |
| [D02](docker/02-images-containers-lifecycle/README.md) | images vs containers, lifecycle, exit codes | why containers "die immediately" |
| [D03](docker/03-inside-containers/README.md) | ports, logs, exec, inspect | 📱 the room votes; 💀 votes vanish |
| [D04](docker/04-first-dockerfile/README.md) | write Dockerfiles, env config | 🎩 one image → three different apps |
| [D05](docker/05-production-dockerfiles/README.md) | multi-stage, caching, PID 1, scanning | 1.3 GB → 13 MB; 10-second stop → instant |
| [D06](docker/06-volumes/README.md) | volumes, bind mounts, backups | 💾 destroy everything, votes survive |
| [D07](docker/07-networking/README.md) | networks, DNS, the `localhost` trap | 🧱 kill a server, 0 failed requests |
| [D08](docker/08-compose/README.md) | Docker Compose, scaling, segmentation | 🦄 "one more thing…" |
| [D09](docker/09-health-restart/README.md) | health checks, restart policies | 💥 press the red button |
| [D10](docker/10-registry-tags/README.md) | registries, tags, digests | why `latest` bites |
| [D11](docker/11-limits-security/README.md) | limits, OOM, non-root, hardening | the fully hardened `docker run` |
| [🔥 Docker scenarios](docker/scenarios/README.md) | **15 break-and-fix incidents** | |

### Track 2: Kubernetes ([overview](kubernetes/README.md))
| Lab | You will… | The moment it clicks |
|---|---|---|
| [K00](kubernetes/00-foundations/README.md) ⭐ | **foundations**: why orchestration, architecture as a container port, desired state & reconciliation (9 diagrams + 50-question quiz) | ⎈ try to out-delete the controller |
| [K01](kubernetes/01-cluster-tour/README.md) | cluster tour, kubectl essentials | Kubernetes runs on Kubernetes |
| [K02](kubernetes/02-pods/README.md) | Pods, init containers, sidecars | CrashLoopBackOff, live |
| [K03](kubernetes/03-namespaces-labels/README.md) | namespaces, labels, selectors | labels are the glue |
| [K04](kubernetes/04-deployments/README.md) | Deployments, self-healing, scaling | 💀 delete every Pod; they come back |
| [K05](kubernetes/05-services/README.md) | Services, DNS, NodePort/LB | 💥 one typo takes the whole room down |
| [K06](kubernetes/06-rollouts/README.md) | rolling updates, rollback | 🎤 **new version mid-vote, 0 failures** |
| [K07](kubernetes/07-config-secrets/README.md) | ConfigMaps, Secrets | 🥞 change tonight's poll live |
| [K08](kubernetes/08-probes/README.md) | startup / liveness / readiness | the probe that kills healthy apps |
| [K09](kubernetes/09-resources-qos/README.md) | requests, limits, QoS, quotas | Pending: "Insufficient cpu" |
| [K10](kubernetes/10-storage-statefulsets/README.md) | PVCs, StatefulSets | databases that keep their identity |
| [K11](kubernetes/11-jobs-cronjobs/README.md) | Jobs, CronJobs | |
| [K12](kubernetes/12-gateway-ingress/README.md) | Gateway API, canary releases | 🦄 watch 10% of traffic flicker to v2 |
| [K13](kubernetes/13-autoscaling/README.md) | HPA, metrics-server | 📈 the Pod wall grows by itself |
| [K14](kubernetes/14-rbac/README.md) | RBAC, ServiceAccounts | 403 Forbidden, explained |
| [K15](kubernetes/15-network-policies/README.md) | NetworkPolicies | 🕵️ block the intruder |
| [K16](kubernetes/16-pod-security/README.md) | securityContext, Pod Security | the API server says no |
| [K17](kubernetes/17-scheduling/README.md) | affinity, taints, PDBs, drain | node maintenance with zero downtime |
| [K18 🏆](kubernetes/18-capstone/README.md) | **capstone: production-grade deploy** | 🔥 the Gauntlet: chaos vs your platform |
| [K19 🔔](kubernetes/19-observability/README.md) | **see everything**: Helm, Prometheus, Grafana, alerts | 🔔 an alert wakes you, a graph explains it |
| [🏁 Projects](kubernetes/projects/README.md) | **two end-to-end projects for your CV**: deploy, scale and update an app; config, secrets, Jobs, CronJobs and a Helm chart | 🚀 build ours, then build your own |
| [K20 🏁](kubernetes/20-projects/README.md) | **two 30-minute projects**: Jenkins ships to your cluster, monitoring emails you when it breaks | 📬 build it live, break it, get the email |
| [🔥 Kubernetes scenarios](kubernetes/scenarios/README.md) | **30 core scenarios in six syllabus sections, 4 minutes each**, plus 30 exercises (five per section, a 30-minute finale among them) | 🧯 every one has a diagram, a `check.sh`, and a test |

### Track 3: CI/CD, Automation, Monitoring & Observability ([overview](cicd-observability/README.md))
| Lab | You will… | The moment it clicks |
|---|---|---|
| [C00](cicd-observability/C00-foundations/README.md) ⭐ | **foundations**: CI vs CD, pipeline design, deployment strategies, metrics/logs/traces, SLI/SLO/SLA, incident response ([quiz](cicd-observability/C00-foundations/quiz.md)) | 🧮 "99.9%" is 43 minutes |
| [C01](cicd-observability/C01-git-based-ci/README.md) | **Git-based CI**: GitHub Actions and GitLab CI | 🤖 a robot refuses your pull request |
| [C02](cicd-observability/C02-jenkins-pipelines/README.md) | **Jenkins architecture** and **Pipeline as Code** | 🏭 Jenkins configured itself from one file |
| [C03](cicd-observability/C03-job-dsl-dynamic/README.md) | **Job DSL** and **dynamic pipelines** | 🪄 one loop makes five jobs |
| [C04](cicd-observability/C04-artifacts-secrets-security/README.md) | **artifacts, secrets, pipeline security** | 🔓 a masked secret still leaks |
| [C05](cicd-observability/C05-images-and-deployment/README.md) | **image builds** and **deployment strategies** (recreate, rolling, blue/green, canary) | 🦄 the pipeline rolls back a buggy canary by itself |
| [C06](cicd-observability/C06-prometheus/README.md) | **metrics and Prometheus**, PromQL | 📈 p95 latency from a histogram |
| [C07](cicd-observability/C07-alerting-grafana/README.md) | **Alertmanager** and **Grafana** dashboards as code | 📬 the alert email lands while you break it |
| [C08](cicd-observability/C08-logs-and-traces/README.md) | **centralized logging** (Loki) and **traces** (Jaeger) | 🔗 click a trace_id, land on the trace |
| [C09](cicd-observability/C09-slo-incident-response/README.md) | **SLIs, SLOs, SLAs** and **incident response** | 🔥 a game day with three incidents |
| [🏁 Ship It](cicd-observability/projects/ship-it/README.md) | a CI/CD factory with Jenkins and GitHub Actions / GitLab CI | 🚀 a commit reaches production on its own |
| [🏁 See Everything](cicd-observability/projects/see-everything/README.md) | Prometheus, Alertmanager and Grafana (+ logs and traces) | 🔔 break it, get the email, find the cause |

### Track 4: Cloud-Native DevOps, Infrastructure as Code & Production Operations ([overview](cloud-native-ops/README.md))
| Lab | You will… | The moment it clicks |
|---|---|---|
| [O00](cloud-native-ops/O00-foundations/README.md) ⭐ | **foundations**: IaC, Terraform vocabulary, the cloud-native workflow, reliability, DORA | 🏗️ "the blueprint is the backup" |
| [O01](cloud-native-ops/O01-terraform-first-steps/README.md) | **Terraform first steps**: plan, apply, drift, a Secret that is not secret | 🔍 read a plan like a detective |
| [O02](cloud-native-ops/O02-state-modules-environments/README.md) | **state, modules, environments**; import and move | 🔒 the lock refuses a second writer |
| [O03](cloud-native-ops/O03-iac-in-cicd/README.md) | **infrastructure in a pipeline**: saved plans, policy, approval, image lifecycle | 🛂 the inspector says no to `latest` |
| [O04](cloud-native-ops/O04-scale-balance-survive/README.md) | **autoscaling, load balancing, reliability** | 💀 kill a Pod mid-rush |
| [O05](cloud-native-ops/O05-backup-security-cost/README.md) | **backup, security, cost, DORA, failure analysis** | 💾 get the order book back |
| [O06](cloud-native-ops/O06-managed-kubernetes/README.md) | **managed Kubernetes** (EKS · GKE · AKS) and day-2 operations | ☁️ same workflow, bigger cluster |
| [🏁 Infra Factory](cloud-native-ops/projects/infra-factory/README.md) | **Terraform + a pipeline** build environments and deploy a containerised app | 🚀 a commit builds prod, after a human says yes |
| [🏁 Production Ready](cloud-native-ops/projects/production-ready/README.md) | the **end-to-end project**: CI/CD + Kubernetes + monitoring + policy + backup + cost + DORA | 🪔 survive the Diwali rush |

## Try it in two minutes
```bash
git clone [https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero.git](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero.git)
cd git-docker-kubernetes-zero-to-hero
./scripts/check-prereqs.sh docker     # are you ready? (this quick start needs only Docker)

docker build -t z2h/api:1.0 apps/api
docker run -d --name showdown -p 8080:8080 z2h/api:1.0
open http://localhost:8080            # 🐱 vs 🐶  (Linux: xdg-open; or just open the URL in a browser)
```

## Does it actually work?
A tutorial that stops working a week after it is published is worse than none, so the labs here are tested. Every Kubernetes break-and-fix scenario has an automated test that runs against a real [kind](https://kind.sigs.k8s.io/) cluster (Kubernetes v1.37); the read-and-answer question exercises have none. GitHub runs all of them every Monday on fresh kind clusters, one section per job, and again whenever a scenario changes. That's the **Kubernetes scenarios** badge at the top of this page. One command (`./tests/scenarios/k8s.sh`) runs each scenario twice: break it, check the symptom, fix it, check it is fixed, clean up, and make sure nothing is left behind. The harness lives in [`tests/scenarios/`](tests/scenarios/); it needs a throwaway cluster and refuses to run against any other. The lab manifests (K02 to K18) have a lighter check: `./tests/labs/validate-labs.sh` asks the cluster's API server to validate every file, without starting a single Pod.

Track 4 checks itself too: `./cloud-native-ops/scripts/selftest.sh` (Terraform validity, policy unit tests, scripts, links), and `./cloud-native-ops/projects/infra-factory/tests/iac-test.sh` runs real Terraform against a throwaway cluster.

The CI/CD track has its own check: `./cicd-observability/scripts/selftest.sh` runs the app's tests, validates every YAML/JSON file, the Compose files and the GitHub Actions workflow, **unit-tests the Prometheus alert rules** with `promtool`, and checks every link.

## Troubleshooting practice
```bash
./labs.sh            # interactive menu: the Git scenarios (Docker and Kubernetes ones are run by hand)
./labs.sh list       # every scenario, by track
```
Docker and Kubernetes scenarios are run by hand from their folders: see [docker/scenarios/README.md](docker/scenarios/README.md) and [kubernetes/scenarios/README.md](kubernetes/scenarios/README.md). `./labs.sh docker clean` and `./labs.sh k8s clean` reset them all.

There are 85 incidents and exercises in all: 10 for Git, 15 for Docker and 60 for Kubernetes. They're the problems people actually hit at work. Someone commits a secret, a push gets rejected, a commit goes missing. An API key leaks into an image, data disappears with a container. Pods crash-loop, get OOM-killed, can't resolve DNS, lose their Service to a wrong label, get denied by RBAC, get cut off by a NetworkPolicy, or sit in a rollout that never finishes. Each one comes with a short story, the symptoms you'd see, hints if you get stuck, and the answer hidden until you want it. When you've done them all, there are 35 more in [troubleshoot-kubernetes-like-a-pro](https://github.com/vellankikoti/troubleshoot-kubernetes-like-a-pro).

## What's where
```
git-docker-kubernetes-zero-to-hero/
├── ROADMAP.md               🗺️ every lab in order, with times and a checklist
├── SHOWTIME.md              🎤 instructor run-of-show
├── 00-setup/                Docker Desktop · kind · minikube · Killercoda
├── apps/
│   ├── api/                 🐱🐶 the Showdown app (Python stdlib + one HTML page)
│   └── frontend/            nginx reverse proxy tier
├── git/                     G00–G07 + troubleshooting/ (8 scenarios) + scripts/lab-start.sh
├── docker/                  D00–D11 + scenarios/ (15 scenarios)
├── kubernetes/              K00–K20 + stack/ (shared manifests) + scenarios/ (6 sections: 30 scenarios + 30 exercises)
├── cicd-observability/      C00–C09 + 2 projects: Jenkins, GitHub Actions, GitLab CI, Prometheus, Grafana, Loki, Jaeger
├── cloud-native-ops/        O00–O06 + 2 projects: Terraform, policy as code, autoscaling, backup and restore, cost, DORA
├── .github/workflows/       chai-stall-ci.yml (the Chai Stall pipeline) · site.yml (publishes the website)
├── assets/                  the course map (edit course-map.html), screenshots, social preview
├── mkdocs.yml               website settings (built by scripts/site/build.py)
├── cheatsheets/             git.md · docker.md · kubectl.md · cicd-observability.md · cloud-native-ops.md
├── scripts/                 check-prereqs.sh · install-metrics-server.sh · install-monitoring.sh · install-jenkins.sh · load-image.sh · link-check.py
├── tests/                   scenario harness (git, docker, kubernetes) + lab manifest check
├── z2h.py                   🐍 run any scenario: python3 z2h.py break S1.2
└── labs.sh                  🔥 Git scenario runner + `docker clean` / `k8s clean`
```

## How a lab is laid out
Every lab follows the same order, so you always know where you are. It opens with what you'll learn and the idea in about a minute, with a diagram. Then you get the hands-on steps, each with the output you should expect. After that comes what's different in production, a challenge to solve yourself, and a short quiz (answers hidden for both). It closes with the troubleshooting scenarios that break the same idea, and a cleanup.

## Cheat sheets
[Git](cheatsheets/git.md) (checkout *and* switch) · [Docker](cheatsheets/docker.md) · [kubectl](cheatsheets/kubectl.md) · [Cloud-native ops](cheatsheets/cloud-native-ops.md) · [CI/CD & observability](cheatsheets/cicd-observability.md)

## Found a problem? Want to help?
- If a step failed or your output looks different, [open an issue](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero/issues/new/choose). Tell me your setup and what you saw. I'd rather fix it once than have the next person hit it too.
- If you want to fix a typo, add a scenario or translate a lab, [CONTRIBUTING.md](CONTRIBUTING.md) explains how.
- It's all under the [MIT License](LICENSE), so you can use it, teach from it and change it. If you run it in a workshop or a college course, I'd love to hear about it, and a link back helps more people find it.

## If this helped you
A **[star on the repo](https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero)** genuinely helps. It's how other beginners find the course. And if you have a friend who is just starting out, send it to them.

Koti

---
*First the why. Then the command.*
