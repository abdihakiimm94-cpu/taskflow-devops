# TaskFlow DevOps

## Project Information

- Author: Abdihakim Mohamed Hasan
- Course: ESOF401 - Software Deployment and Maintenance
- Academic Year: 2026-2027

## Project Overview

TaskFlow is a lightweight REST API demonstrating
software packaging, automated CI/CD, monitoring
and centralized logging.

## Technology Stack

- Python 3.12 and Flask
- Gunicorn
- Docker and Docker Compose
- GitHub Actions
- Pytest
- Prometheus
- Grafana
- Grafana Loki
- Grafana Alloy

## Prerequisites

- Git
- Docker Engine or Docker Desktop
- Docker Compose
- Python 3.12 for local testing

## Installation and Deployment

    git clone https://github.com/abdihakiimm94-cpu/taskflow-devops.git
    cd taskflow-devops
    docker compose up -d --build

Verify the running services:

    docker compose ps

## Service Access

| Service | URL |
| --- | --- |
| TaskFlow API | http://localhost:8000 |
| Application Health | http://localhost:8000/health |
| Application Metrics | http://localhost:8000/metrics |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| Loki Readiness | http://localhost:3100/ready |

On first Grafana login, use the default local
administrator account and change its password.

## Application Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /health | Application health |
| GET | /tasks | Retrieve tasks |
| POST | /tasks | Create a task |
| PATCH | /tasks/{id} | Complete a task |
| GET | /metrics | Prometheus metrics |

## Generate Application Traffic

Check health:

    curl http://localhost:8000/health

Create a task:

    curl -X POST http://localhost:8000/tasks \
      -H "Content-Type: application/json" \
      -d '{"title":"Deployment demonstration"}'

Retrieve tasks:

    curl http://localhost:8000/tasks

Generate an intentional HTTP 400 error:

    curl -X POST http://localhost:8000/tasks \
      -H "Content-Type: application/json" \
      -d '{}'

## Automated Testing

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m pytest -v

The test suite contains seven automated tests
covering health, task operations, input validation,
missing tasks and metrics.

## CI/CD Pipeline

GitHub Actions automatically performs:

1. Source code checkout
2. Python environment setup
3. Dependency installation
4. Syntax validation
5. Automated testing
6. Docker image packaging
7. Temporary container deployment
8. Application health verification
9. Container log inspection and cleanup

## Monitoring

Prometheus scrapes the application metrics
endpoint every five seconds.

Verify the monitoring target:

http://localhost:9090/targets

Open the provisioned Grafana dashboard:

http://localhost:3000/d/taskflow-monitoring

The dashboard contains four panels:

- Total HTTP requests
- Total HTTP errors
- Average response time
- Application availability (Prometheus target)

## Centralized Logging

Grafana Alloy collects TaskFlow container logs
and forwards them to Loki.

Open Grafana Explore and select Loki.

Retrieve application logs:

    {service="taskflow"}

Filter WARNING logs:

    {service="taskflow"} | json | __error__="" | level="WARNING"

## Stop the System

    docker compose down

## Known Limitations

- Tasks are stored in memory and reset on restart.
- Gunicorn uses a single worker.
- The deployment is intended for local demonstration.
- CI validates the application container rather than
  deploying to a permanent production server.
- Alloy requires Docker socket access, which would
  need additional security controls in production.

## Project Status

Application development, automated testing,
containerization, CI/CD, monitoring and
centralized logging have been implemented
and demonstrated successfully.
