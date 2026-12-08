# DevOps Final Hands-On Assessment
**Course:** Git, Docker & Kubernetes: Zero to Hero  
**Duration:** 60 Minutes | **Total Marks:** 100  

| Section | Topic | Format | Marks | Suggested Time |
| :--- | :--- | :--- | :---: | :---: |
| **Section A** | Git Fundamentals | 10 Short Theory / Command Qs (1 mark each) | 10 | 5 mins |
| **Section B** | Terraform Core Workflow | 10 Scenario-Based Theory Qs (1 mark each) | 10 | 5 mins |
| **Section C** | Docker Hands-On | 2 × 5 Marks + 2 × 10 Marks | 30 | 15 mins |
| **Section D** | Kubernetes Hands-On | 2 × 5 Marks + 4 × 10 Marks | 50 | 35 mins |

**Instructions:**
- Write exact commands and brief outputs where asked.
- For Sections C and D, run every command in your terminal (Docker Desktop / `kind` / `minikube` / Killercoda) and record the commands used.

---

## Section A: Git Fundamentals (10 Marks)
*Answer each question in one line or with the exact Git command (1 mark each).*

1. Which command initializes a brand-new Git repository in your current directory?
   git init
   
3. What is the difference between the **working directory** and the **staging area**?
   Working Directory: Where you edit files. Staging Area: Where you prepare changes for the next commit.
   
5. Which command shows you modified, staged, and untracked files in your repo?
   git status
   
7. Write the command to stage a single file named `app.py` and commit it with the message `"add app"`.
   git add app.py , git commit -m "add app"
   
9. Which command shows the line-by-line changes you made to tracked files *before* staging them?
    git diff
   
11. How do you create a new branch named `feature-login` and switch to it in a single command?
    git switch -c feature-login
    
13. You are on `main` and want to bring in commits from `feature-login`. Which command do you run?
    git merge feature-login
    
15. What is the difference between `git fetch` and `git pull`?
    git fetch, git pull
    
17. Why is `git revert` safer than `git reset --hard` on a shared branch like `main`?
    git revert creates a new commit that undoes changes, preserving history. git reset --hard rewrites history and can discard changes.
    
19. Which Git command helps you find the exact commit that introduced a bug by binary-searching through commit history?
    git bisect

---

## Section B: Terraform Core Workflow (10 Marks)
*All 10 questions focus on `terraform init`, `terraform fmt`, `terraform plan`, `terraform apply`, and `terraform destroy` (1 mark each).*

1. You clone a Terraform repo and immediately run terraform plan, but it fails with a missing provider plugin error. Which command did you forget to run first?
terraform init

2. You already initialized your project last week, but today you added a new kubernetes provider block to main.tf. Which command must you re-run before planning?
terraform init

3. Your team's .tf files have inconsistent indentation. Which command automatically rewrites them into standard canonical formatting?
terraform fmt

4. True or False: Running terraform fmt checks whether your resource arguments and cloud credentials are valid.
False. It only formats the Terraform code.

5. You want to preview exactly which resources will be created, changed, or deleted without making any real changes. Which command do you run?
terraform plan

6. Why is terraform plan -out=tfplan followed by terraform apply tfplan preferred in production over running terraform apply directly?
It saves the reviewed execution plan and applies exactly that plan, ensuring predictable changes.

7. You run terraform apply successfully. Immediately afterward, without editing any .tf files, you run terraform apply a second time. What happens to your infrastructure?
No changes are made because the infrastructure already matches the configuration.

8. In a CI/CD pipeline, terraform apply and terraform destroy hang waiting for you to type yes. Which flag bypasses this interactive prompt?
-auto-approve

9. How does terraform destroy know which real-world resources belong to your project and should be deleted?
It uses the Terraform state file (terraform.tfstate) to track managed resources.

10. Before tearing down an environment, you want to preview the exact list of resources that will be deleted without actually deleting them yet. Which command do you run?
terraform plan -destroy

---

## Section C: Docker Hands-On (30 Marks)

### Q1. Container Lifecycle & Logs (5 Marks)
1. Run an `nginx:alpine` container in detached mode named `exam-web`, mapping host port `8081` to container port `80`. *(2 marks)*
2. Verify the container is running and test it with `curl http://localhost:8081` (or your browser). *(1 mark)*
3. Display the last 5 lines of logs from `exam-web`. *(2 marks)*

### Q2. Exec, Inspect & Cleanup (5 Marks)
1. Run a command inside the running `exam-web` container to print its hostname. *(2 marks)*
2. Use `docker inspect` to find the container's IP address. *(1 mark)*
3. Stop and remove `exam-web` cleanly. *(2 marks)*

### Q3. Build & Run a Custom Image (10 Marks)
Create a directory `docker-exam` containing an `index.html` file with the text `Hello from DevOps Exam`.
1. Write a `Dockerfile` using `nginx:alpine` as the base image that copies `index.html` into `/usr/share/nginx/html/index.html` and exposes port `80`. *(4 marks)*
2. Build the image with the tag `exam-site:v1`. *(3 marks)*
3. Run a container named `my-site` from `exam-site:v1` on host port `8082` and verify `curl http://localhost:8082` returns your custom text. *(3 marks)*

### Q4. Persistence & Container Networking (10 Marks)
1. Create a custom bridge network named `exam-net` and a named volume named `exam-vol`. *(2 marks)*
2. Start a `redis:alpine` container named `exam-redis` attached to `exam-net`, mounting `exam-vol` to `/data`. *(4 marks)*
3. Run a temporary `alpine` container on `exam-net` and verify it can reach `exam-redis` by name (e.g., `ping -c 2 exam-redis`). *(4 marks)*

---

## Section D: Kubernetes Hands-On (50 Marks)

### Q1. Namespaces & Pods (5 Marks)
1. Create a namespace named `exam-ns`. *(1 mark)*
2. Inside `exam-ns`, create a Pod named `web-pod` running `nginx:alpine` with the label `app=web`. *(2 marks)*
3. Verify the Pod is `Running` and display its internal IP address using `-o wide`. *(2 marks)*

### Q2. ConfigMaps & Environment Variables (5 Marks)
1. Create a ConfigMap named `app-config` in `exam-ns` with the key-value pair `APP_MODE=exam`. *(2 marks)*
2. Create a Pod named `cfg-pod` using `busybox` (command: `sleep 3600`) that injects `APP_MODE` from `app-config` as an environment variable. *(2 marks)*
3. Run `kubectl exec` inside `cfg-pod` to print the value of `APP_MODE`. *(1 mark)*

### Q3. Deployments, Self-Healing & Scaling (10 Marks)
1. Create a Deployment named `showdown-web` in `exam-ns` using image `nginx:1.25-alpine` with `3` replicas. *(4 marks)*
2. Delete one of the Pods manually and verify that Kubernetes automatically recreates a replacement Pod. *(3 marks)*
3. Scale `showdown-web` up to `5` replicas and verify all 5 Pods are `Running`. *(3 marks)*

### Q4. Services & In-Cluster DNS (10 Marks)
1. Expose the `showdown-web` Deployment with a ClusterIP Service named `showdown-svc` on port `80` targeting container port `80`. *(4 marks)*
2. Verify that the Service has active endpoints matching your Pod IPs (`kubectl get endpoints`). *(3 marks)*
3. Launch a temporary `curlimages/curl` or `busybox` Pod in `exam-ns` and fetch the page using the Service name `http://showdown-svc`. *(3 marks)*

### Q5. Rolling Update & Rollback (10 Marks)
1. Update the `showdown-web` Deployment image from `nginx:1.25-alpine` to `nginx:1.26-alpine`. *(3 marks)*
2. Monitor the rollout status until complete and check the rollout history. *(3 marks)*
3. Roll back `showdown-web` to the previous revision and confirm the image is back to `nginx:1.25-alpine`. *(4 marks)*

### Q6. Troubleshooting: Break & Fix (10 Marks)
Apply the broken manifest below in `exam-ns`, then diagnose and fix **both** issues:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: broken-pod
  namespace: exam-ns
  labels:
    app: api-server
spec:
  containers:
    - name: web
      image: nginx:does-not-exist
      ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: broken-svc
  namespace: exam-ns
spec:
  selector:
    app: wrong-label
  ports:
    - port: 80
      targetPort: 80
```

1. Identify why `broken-pod` fails to start and fix the image to `nginx:alpine`. *(5 marks)*
2. Identify why `broken-svc` has no endpoints (`<none>`) and fix the selector so traffic routes to `broken-pod`. *(5 marks)*
