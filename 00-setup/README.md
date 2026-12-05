# Setup: install only what you need, when you need it

You don't need everything on day one. The course comes in steps, and each step needs one more tool than the last. Install each one just before you start its track, not all of them up front.

| You're starting… | Install | Time | Check it with |
|---|---|---|---|
| **Track 0: Git** | [Git and a terminal](#step-1-git-for-track-0) | 5 min | `./scripts/check-prereqs.sh git` |
| **Track 1: Docker** | + [Docker](#step-2-docker-for-track-1) | 15 min | `./scripts/check-prereqs.sh docker` |
| **Track 2: Kubernetes** | + [a small cluster](#step-3-a-kubernetes-cluster-for-track-2) | 10 min | `./scripts/check-prereqs.sh` |
| **Tracks 3 and 4: CI/CD, observability, Terraform** | + [Helm and a bit more memory](#step-4-helm-for-tracks-3-and-4) | 5 min | `./scripts/check-prereqs.sh` |

**If you only want to learn Git, do Step 1 and stop there.** Docker and Kubernetes can wait until you get to them.

> 🌐 **Can't install anything?** (A locked-down office laptop, a Chromebook, a lab PC.) Use [Killercoda](#no-install-at-all-killercoda), a free Linux machine in your browser. Every track works there.

---

## Step 1: Git (for Track 0)

**1. A terminal.** On macOS use **Terminal**, and on Linux use your usual terminal. On **Windows**, install Git (below) and use **Git Bash**, which comes with it. Use Git Bash for every command in this course, not PowerShell or CMD.

**2. Git.** Check whether you already have it:
```bash
git --version          # anything 2.30 or newer is fine
```
If it isn't there:

| Your computer | Install Git with |
|---|---|
| macOS | `xcode-select --install` (or `brew install git`) |
| Ubuntu / Debian | `sudo apt install git` |
| Windows | the installer from [git-scm.com](https://git-scm.com/download/win). The defaults are fine, and it includes Git Bash |

**3. Get the course** and go into its folder. Every command in the course runs from here:
```bash
git clone https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero.git
cd git-docker-kubernetes-zero-to-hero
./scripts/check-prereqs.sh git
```
When it says `Ready for Track 0`, you're done. Any laptop will do for this track, and it works offline once you've cloned the course.

➡️ Start with **[G00 · Git Foundations](../git/00-foundations/README.md)**.

---

## Step 2: Docker (for Track 1)

Come back here when you finish the Git track (or now, if Git is old news for you).

| Your computer | Install |
|---|---|
| **Windows or macOS** | [Docker Desktop](https://www.docker.com/products/docker-desktop/). Start it and wait until the whale icon says **running**. On Windows it sets up WSL 2 for you, so say yes when it asks. |
| **Linux** | [Docker Engine](https://docs.docker.com/engine/install/) and the Compose plugin (`docker-compose-plugin`). Then run `sudo usermod -aG docker $USER` and log out and back in, so you don't need `sudo` for every command. |

In Docker Desktop, go to **Settings → Resources** and give it **4 CPUs and 6 GB of memory** if your laptop can spare it. Leave Kubernetes switched **off** for now.

Check it:
```bash
docker run --rm hello-world
./scripts/check-prereqs.sh docker
```
When it says `Ready for Track 1`, you're done. **Recommended laptop from here on:** 4 CPUs, 8 GB RAM and 20 GB of free disk.

➡️ Start with **[D00 · Docker Foundations](../docker/00-foundations/README.md)**.

---

## Step 3: a Kubernetes cluster (for Track 2)

Now you need a small Kubernetes cluster and `kubectl`, the tool that talks to it. Pick **one** of these. Every lab works on all four, so choose whichever suits your laptop:

| Option | Best for | Multi-node (needed only for K17) |
|---|---|---|
| **[A. Docker Desktop](#option-a-docker-desktop-easiest)** | Windows and macOS. The easiest, because you already have it | ➖ (✅ if you choose the kind provisioner) |
| **[B. Docker + kind](#option-b-docker--kind)** | Linux, or anyone who wants the exact course cluster | ✅ |
| **[C. minikube](#option-c-minikube)** | people who already use minikube | ✅ (`--nodes 2`) |
| **[D. Killercoda](#no-install-at-all-killercoda)** | no install, any browser | ✅ |

### Option A: Docker Desktop (easiest)
1. **Settings → Kubernetes → Enable Kubernetes → Apply & restart.** It installs `kubectl` for you.
   - It offers two provisioners, **kubeadm** (single node) and **kind** (can be multi-node). Either works.
2. Check it:
```bash
kubectl config use-context docker-desktop
kubectl get nodes
```

### Option B: Docker + kind
Install `kubectl` and [kind](https://kind.sigs.k8s.io/docs/user/quick-start/#installation):
```bash
# macOS
brew install kind kubectl
# Linux (amd64); for kubectl see https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/
curl -Lo ./kind https://kind.sigs.k8s.io/dl/latest/kind-linux-amd64 && chmod +x kind && sudo mv kind /usr/local/bin/
```
Create the course cluster: 1 control plane and 2 workers, with NodePort 30080 mapped to your laptop.
```bash
kind create cluster --name z2h --config 00-setup/kind-cluster.yaml
kubectl get nodes
```
Delete it when you're done: `kind delete cluster --name z2h`

> **If `kubectl get nodes` never shows the nodes as Ready (or `kind create cluster` fails with a kubelet error).** The course pins Kubernetes **v1.37**, and the v1.37 kubelet refuses to start on a host that uses **cgroup v1**. Check yours:
> ```bash
> docker info --format '{{.CgroupVersion}}'     # 2 is fine; 1 means an older Linux setup
> ```
> Recent Docker Desktop (macOS, Windows/WSL2) and current Linux distributions use cgroup v2 and need nothing. If you see `1`, either switch the host to cgroup v2 or run the course on an older Kubernetes: replace `kindest/node:v1.37.0` with `kindest/node:v1.34.8` in `00-setup/kind-cluster.yaml` (three lines), then create the cluster again. The labs behave the same.

### Option C: minikube
```bash
minikube start --cpus 4 --memory 6g
# for the multi-node lab (K17) and NetworkPolicy enforcement (K15):
minikube start -p z2h --nodes 2 --cni calico --cpus 2 --memory 4g
```

### Then, on any option: let the cluster measure itself
Do this once, right after your cluster is up. It makes `kubectl top` work from the first lab, and the K01 tour, the autoscaling lab (K13) and scenario S5.3 all rely on it:
```bash
./scripts/install-metrics-server.sh
kubectl top nodes
./scripts/check-prereqs.sh
```
The install script uses the pinned upstream release (on minikube it turns on the built-in addon). It allows the lab clusters' self-signed kubelet certificates, which you should never do in production, and waits about a minute for the first numbers. It's safe to run again.

**Course images: nothing to build.** The Kubernetes labs pull the course images from Docker Hub (`vellankikoti/z2h-api`, `vellankikoti/z2h-frontend`, `vellankikoti/canteen-rush`), built for both amd64 and arm64, so any cluster with internet access just pulls them. You build the same images yourself in the Docker labs. To run *your* build on Kubernetes instead, see [K01 Step 8](../kubernetes/01-cluster-tour/README.md).

➡️ Start with **[K00 · Kubernetes Foundations](../kubernetes/00-foundations/README.md)**. The [Kubernetes track page](../kubernetes/README.md) also lists a few optional helpers (shell completion, `kubens`) that make daily work faster.

---

## Step 4: Helm (for Tracks 3 and 4)

The CI/CD, observability and Terraform tracks run real tools (Jenkins, Prometheus, Grafana) on your cluster, so they need two more things:

1. **Helm**, the package manager for Kubernetes: see [how to install it](../kubernetes/README.md#5-helm-the-package-manager-of-kubernetes). It takes about 3 minutes.
2. **More memory:** about 3 GB free for one project at a time. In Docker Desktop, raise **Settings → Resources → Memory** to 6–8 GB.

You **don't** need to install Terraform yourself, because [O01](../cloud-native-ops/O01-terraform-first-steps/README.md) does it for you in its first step. And if you have no cluster at all, Track 3 also has a [Docker Compose edition](../cicd-observability/compose-edition/README.md) that needs only Docker.

Want a cluster that lives on your laptop until you stop it? [Run every project on your own computer](../cicd-observability/local-cluster/README.md) has a one-command kind setup.

---

## No install at all: Killercoda
1. Go to https://killercoda.com/playgrounds and sign in (it's free).
2. Open the **Ubuntu** playground for the Git and Docker tracks (Git and Docker are already installed), or the **Kubernetes** playground for Track 2 onwards (2 nodes, `kubectl` ready).
3. In its terminal:
```bash
git clone https://github.com/vellankikoti/git-docker-kubernetes-zero-to-hero.git
cd git-docker-kubernetes-zero-to-hero
```
4. To open a web page (port-forward, NodePort), use the top-right menu **Traffic / Ports** and type the port number.

⏳ Killercoda sessions end after about an hour (longer on paid plans), and everything on them disappears. Push anything you want to keep to your own GitHub.

---

## Teaching a class? Do this the night before
Conference Wi-Fi is slow, so download everything in advance:
```bash
./scripts/check-prereqs.sh --pull
```
It checks every tool and pre-pulls all the images the course uses, so nothing has to download in the room. 📶 The [SHOWTIME guide](../SHOWTIME.md) has the rest of the night-before checklist.

## Common setup problems
| Symptom | Fix |
|---|---|
| `git: command not found` on Windows | You're in PowerShell or CMD. Open **Git Bash** instead |
| `Cannot connect to the Docker daemon` | Docker Desktop isn't running. Start it and wait for the whale |
| `permission denied ... docker.sock` (Linux) | Run `sudo usermod -aG docker $USER`, then log out and back in |
| `kubectl: connection refused` / `localhost:8080` | No cluster, or the wrong one: `kubectl config get-contexts` |
| Pods `ErrImagePull` / `ImagePullBackOff` for `vellankikoti/...` | The node can't reach Docker Hub. Check its internet access, and the exact image name and tag (`kubectl describe pod` shows the pull error) |
| `port is already allocated` | Something else is using that port. Pick another (`-p 8081:8080`) |
| Apple Silicon: `platform (linux/amd64) does not match` | Only a warning for Intel-only images. Docker emulates them |
| Very slow first run | It's downloading images. Run `./scripts/check-prereqs.sh --pull` beforehand |
