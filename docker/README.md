# Track 1: Docker

"It works on my machine" is where this track starts. By the end you'll package an app into an image anyone can run, wire several containers together with Compose, and look inside a misbehaving container the way an on-call engineer does at 2 a.m.: logs first, then `exec`, then `inspect`.

If you're new, don't skip D00. It's long, but it's where containers stop being magic and start being a Linux process with a few clever limits around it.

| # | Lab | Time | Level |
|---|---|---|---|
| **D00** ⭐ | [**Docker Foundations**: why containers exist, how Docker works](00-foundations/README.md) · [quiz](00-foundations/quiz.md) | 2.5–3h | 🟢 |
| D01 | [First Steps & the Image Arcade](01-first-steps/README.md) | 30m | 🟢 |
| D02 | [Images & the Container Lifecycle](02-images-containers-lifecycle/README.md) | 40m | 🟢 |
| D03 | [Meet the Showdown: ports, logs, exec, inspect](03-inside-containers/README.md) | 45m | 🟢 |
| D04 | [Your First Dockerfile](04-first-dockerfile/README.md) | 45m | 🟢 |
| D05 | [Production-Grade Dockerfiles](05-production-dockerfiles/README.md) | 60m | 🟡 |
| D06 | [Volumes & Persistent Data](06-volumes/README.md) | 40m | 🟢→🟡 |
| D07 | [Container Networking](07-networking/README.md) | 45m | 🟡 |
| D08 | [Docker Compose](08-compose/README.md) | 50m | 🟡 |
| D09 | [Health Checks & Restart Policies](09-health-restart/README.md) | 35m | 🟡 |
| D10 | [Registries, Tags & Digests](10-registry-tags/README.md) | 35m | 🟡 |
| D11 | [Resource Limits & Security](11-limits-security/README.md) | 45m | 🟡→🔴 |
| 🔥 | [Break-and-fix scenarios D01 … D15](scenarios/README.md) | 3–4h | 🟢→🟡 |

**How the labs connect:** D03 ends badly on purpose. You replace the container and every vote is gone. D06 gets them back for good with Redis and a volume, D07 puts a load balancer in front, and D08 packs the whole thing into one Compose file and ships v2.

Next track: [Kubernetes](../kubernetes/README.md)
