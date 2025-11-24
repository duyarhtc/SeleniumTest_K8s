
# Selenium Test Automation on Kubernetes

## Project Overview

This project automates end-to-end testing for the Insider website using Selenium and Kubernetes. It leverages a Test Controller Pod to manage test cases and a Chrome Node Pod to execute them in a headless browser.

## Architecture and System Requirements

### Components

- **Test Controller Pod:** Reads test cases from the `tests/` directory and dispatches them to the Chrome Node Pod.
- **Chrome Node Pod:** Runs Selenium tests using a headless Chrome browser.
- **Inter-Pod Communication:** The Test Controller Pod communicates with the Chrome Node Pod via Kubernetes Service or DNS (`http://chrome-node:4444/wd/hub`).

### Supported Architectures

- **AMD64 (Intel/AMD):** YAML files are configured for AMD64 architecture by default (AWS EC2/EKS, Intel-based local machines).  
- **ARM64 (Apple M1/M2):** Update images in the YAML files:  
  - `controller-deployment.yaml`: use an ARM-compatible controller image (`235831/insider-test-controller`)  
  - `node-deployment.yaml`: replace Chrome image with `selenium/standalone-chromium:latest`

---

## Project Structure

```text
insider_test/
├── Dockerfile                  # Dockerfile for Test Controller or Chrome Node
├── README.md                   # Project documentation
├── k8s/                        # Kubernetes YAML files
│   ├── controller-deployment.yaml
│   ├── node-deployment.yaml
│   └── service.yaml
├── run_tests.py                # Python script to execute tests
├── pytest.ini                  # Pytest configuration
├── requirements.txt            # Python dependencies
├── utils/                      # Helper functions
│   ├── __init__.py
│   └── driver_factory.py
├── pages/                      # Page Object Model classes
│   ├── __pycache__/
│   ├── base_page.py
│   ├── careers_page.py
│   ├── home_page.py
│   └── qajob_page.py
└── tests/                      # Test scenarios
    ├── __pycache__/
    ├── test_careers.py
    ├── test_home.py
    └── test_qajob.py
```
## Local Deployment with Minikube

To test the project locally using Minikube, follow these steps:

Stop and delete any existing Minikube cluster (optional, if one is already running):

```bash
  minikube stop
  minikube delete
```


Start Minikube using Docker driver:
```bash
minikube start --driver=docker
```

Load local Docker images into Minikube:
Ensure your Insider test images (e.g., 235831/insider-test-controller or 235831/insider-test-controller-amd64 ) are available locally and load them into Minikube:

Example:

```bash
  minikube image load 235831/insider-test-controller    (for 64-bit ARM mimarisi (Apple M1/M2, Raspberry Pi 4, AWS Graviton))
  minikube image load 235831/insider-test-controller-amd64  (for 64-bit x86 mimarisi (Intel / AMD)
```

Deploy Kubernetes resources (Controller, Node, Service):

```bash
kubectl apply -f k8s/controller-deployment.yaml
kubectl apply -f k8s/node-deployment.yaml
kubectl apply -f k8s/service.yaml
```

Run tests locally via the controller pod:

```bash
python3 run_tests.py
```


## AWS EKS Deployment with EC2

This section explains how to deploy and manage the Kubernetes-based Selenium test automation system on AWS EKS using an EC2 instance. A free-tier **t2.micro** instance is sufficient for testing.

---

### 1. Install Required Tools

#### a) kubectl – Kubernetes command-line tool

```bash
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
chmod +x kubectl
sudo mv kubectl /usr/local/bin/
kubectl version --client
```
#### b) AWS CLI – For AWS commands and cluster access:

```bash
sudo yum install aws-cli -y
aws configure   # Enter your AWS Access Key, Secret Key, region, and output format
```

### c) eksctl – To create and manage EKS clusters:

```bash
curl --silent --location "https://github.com/weaveworks/eksctl/releases/latest/download/eksctl_$(uname -s)_amd64.tar.gz" | tar xz
sudo mv eksctl /usr/local/bin/
eksctl version
```

### 2. Create an EKS Cluster (Example)

```bash
eksctl create cluster \
--name insider-testops \
--region us-east-1 \
--nodes 2 \
--node-type t2.micro \
--nodes-min 1 \
--nodes-max 5 \
--managed
```


This will create a managed EKS cluster with 2 t2.micro nodes (scalable between 1–5 nodes).

### 3. Configure kubectl to Use the Cluster
```bash
aws eks --region us-east-1 update-kubeconfig --name insider-testops
```
```bash
kubectl get nodes
```


This updates your kubeconfig and allows kubectl to manage your EKS cluster.

You should see your nodes listed as Ready.

### 4. Deploy Your Kubernetes Resources
  From the project root on EC2
```bash
kubectl apply -f k8s/controller-deployment.yaml
kubectl apply -f k8s/node-deployment.yaml
kubectl apply -f k8s/service.yaml
```

  Check pod status

```bash
kubectl get pods
kubectl get pods -o wide
```

Ensure both test-controller and chrome-node pods are Running.

### 5. Monitor and Debug Pods
  View logs
```bash
kubectl logs <pod-name>
```

  Access a pod container
```bash
kubectl exec -it <pod-name> -- /bin/bash
```

  Describe pod for detailed status and events
```bash
kubectl describe pod <pod-name>
```

### 6. Run Tests on EC2
  From the project root
```bash
python3 run_tests.py
```


The script will:

Deploy the Kubernetes resources (if not already deployed)

Wait until chrome-node and test-controller pods are ready

Execute Selenium tests inside the test-controller pod

### 7. Cleanup

