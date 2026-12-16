# Flask CI/CD + Kubernetes + Monitoring

![GitHub Actions](https://github.com/erfanbehzadi/flask-cicd-k8s-monitoring/actions/workflows/ci.yml/badge.svg?branch=main)

A DevOps portfolio project demonstrating how a small Flask application is tested, containerized, delivered through GitLab CI/CD, deployed to Kubernetes, and prepared for monitoring.

## Project overview

The repository contains:

- A Flask application with a home endpoint and a health-check endpoint.
- A Dockerfile for building the application image.
- Kubernetes Deployment, Service, and Ingress manifests.
- A GitLab CI/CD pipeline that builds and pushes the image and provides a manual Kubernetes deployment stage.
- A monitoring directory documenting the Prometheus and Grafana setup.

## Automated validation

GitHub Actions runs on pushes and pull requests targeting `main`. It performs the following checks:

1. Installs the application's Python dependencies.
2. Runs the Flask unit tests for `/` and `/health`.
3. Validates the Kubernetes manifests against their Kubernetes schemas.
4. Builds the Docker image.
5. Starts the built container and sends HTTP requests to both endpoints, checking their JSON responses.

The workflow validates the application and deployment configuration; it does **not** publish an image to Docker Hub or deploy to a live Kubernetes cluster. Image publishing and the manual deployment stage remain part of the GitLab pipeline.

## Application endpoints

| Method | Endpoint | Expected response |
|:---|:---|:---|
| GET | `/` | JSON containing the message, hostname, and application version |
| GET | `/health` | HTTP 200 with `{"status":"healthy"}` |

## Technologies

- Python 3.11 and Flask
- Docker
- Kubernetes (Deployment, Service, Ingress)
- GitLab CI/CD
- GitHub Actions
- Nginx Ingress
- Prometheus and Grafana (monitoring configuration)

## Run locally

Build and run the application with Docker Compose:

```bash
docker compose up -d --build
```

Check the endpoints:

```bash
curl http://localhost:5000/
curl http://localhost:5000/health
```

Stop the local container:

```bash
docker compose down
```

## Run unit tests locally

Install dependencies and run the test suite from the repository root:

```bash
python -m pip install -r app/requirements.txt
python -m unittest discover --start-directory tests --verbose
```

## Project structure

```text
.
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── app.py
│   └── requirements.txt
├── k8s/
│   ├── deployment.yaml
│   ├── ingress.yaml
│   └── service.yaml
├── monitoring/
│   └── README.md
├── tests/
│   └── test_app.py
├── .gitlab-ci.yml
├── Dockerfile
├── docker-compose.yml
└── README.md
```
