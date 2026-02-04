
## Overview
This project demonstrates a complete DevOps pipeline using: - Python Flask application
- Docker containerization
- Jenkins CI/CD
- Kubernetes deployment
- Python automation scripts
- Prometheus monitoring

## Architecture
Developer → GitHub → Jenkins → Docker → Kubernetes → Service

## How to Run

### Start Kubernetes
minikube start

### Build Docker Image
docker build -t devops-app -f docker/Dockerfile .

### Deploy to Kubernetes
kubectl apply -f k8s/

### Access App
minikube service devops-service

## Automation
- health_check.py → checks service status
- auto_deploy.py → restarts deployment

## Tools Used
Python, Flask, Docker, Jenkins, Kubernetes, Prometheus

