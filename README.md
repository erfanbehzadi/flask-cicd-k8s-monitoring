# Flask CI/CD + Kubernetes + Monitoring

![GitHub Actions](https://github.com/erfanbehzadi/flask-cicd-k8s-monitoring/actions/workflows/ci.yml/badge.svg?branch=main)

A complete DevOps project that demonstrates building, containerizing, deploying, and monitoring a simple Flask application using modern DevOps tools.

## Project Overview

This project includes:

- A simple Flask web application
- Dockerized application
- Kubernetes manifests (Deployment, Service, Ingress)
- GitLab CI/CD pipeline for building and pushing Docker images
- Basic monitoring structure with Prometheus & Grafana in mind

## Automated validation

GitHub Actions runs the Flask endpoint unit tests, validates the Kubernetes manifests against their schemas, builds the Docker image, and starts the container to check both HTTP endpoints. The existing GitLab pipeline remains responsible for the GitLab-side image publishing and manual Kubernetes deployment stage.

## Technologies Used

- Python + Flask
- Docker
- Kubernetes
- GitLab CI/CD
- Nginx Ingress
- Prometheus + Grafana

## Project Structure

```text
├── app/
│   ├── app.py
│   └── requirements.txt
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── monitoring/
├── Dockerfile
├── docker-compose.yml
├── .gitlab-ci.yml
└── README.md
