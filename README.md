## Project Overview

This project is a **Users List** application deployed on Kubernetes in AWS:

- **Frontend**: Displays a table of users and allows searching by ID.  
- **Backend**: Provides REST API endpoints to fetch user data and includes a /doc route for Swagger documentation.


---

## Architecture

![Architecture Diagram](architecture.png)

##  CI/CD Flows

###  Continuous Integration (CI)

**Flow:**  
Developer → Push to GitHub → CI Pipeline Trigger → Lint → Tests → Build → Image Scan → Push to ECR

1. **Push to GitHub** – Developers commit and push changes to the main or feature branches.  
2. **Pipeline Trigger** – A CI pipeline (**GitHub Actions**) is automatically triggered upon code push.  
3. **Lint** – Code is analyzed for syntax and style issues to maintain quality.  
4. **Tests** – Automated unit and integration tests are executed to ensure reliability.  
5. **Build** – Docker images are built for both the frontend and backend services.  
6. **Image Scan** – The built Docker images are scanned for security vulnerabilities.  
7. **Push to ECR** – Clean, verified images are pushed to **AWS Elastic Container Registry (ECR)** for deployment.


###  Continuous Deployment (CD)

**Flow:**  
ArgoCD → Monitors GitHub Helm Chart Repo → Detects Changes → Syncs → Deploys to Kubernetes

1. **ArgoCD Sync** – **ArgoCD** continuously monitors the GitHub repository containing Helm charts or Kubernetes manifests.  
2. **Fetch & Compare** – When new commits are detected, ArgoCD compares the live cluster state with the desired state from Git.  
3. **Deploy** – ArgoCD automatically applies updates, rolling out the new application version to the Kubernetes cluster.  
4. **Status & Rollback** – ArgoCD provides real-time deployment status and supports quick rollback if necessary.


### Visual Overview

**Components:**

- Namespaces:
  - `userlist-frontend`
  - `userlist-backend`
- Deployments:
  - `userslist-frontend`
  - `userslist-backend`
- Services:
  - `userslist-frontend` (ClusterIP, port 5001)
  - `userslist-backend` (ClusterIP, port 5000)

- ECR:
  - `926806297399.dkr.ecr.us-east-1.amazonaws.com`
  
- Ingress (NGINX) for external access:
  - `userlist-frontend.nadav.services`
  - `userlist-backend.nadav.services`
  - `argocd.nadav.services`



## Installation

generate access to ecr from argoCD

```bash
kubectl create secret docker-registry ecr-registry \
  --docker-server=926806297399.dkr.ecr.us-east-1.amazonaws.com \
  --docker-username=AWS \
  --docker-password $(aws ecr get-login-password --region us-east-1) \
  -n <ENTER_NAMESPACE>
