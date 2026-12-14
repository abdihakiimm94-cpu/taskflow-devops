# TaskFlow DevOps

## Project Overview

TaskFlow is a lightweight task management REST API
developed for the ESOF401 Software Deployment
and Maintenance final assignment.

## Technology Stack

- Python 3.12
- Flask
- Gunicorn
- Docker
- Docker Compose
- Pytest
- Prometheus Client

## Application Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /health | Application health |
| GET | /tasks | Retrieve tasks |
| POST | /tasks | Create a task |
| PATCH | /tasks/{id} | Complete a task |
| GET | /metrics | Monitoring metrics |

## Run with Docker Compose

    docker compose up -d --build

## Check Application Health

    curl http://localhost:8000/health

## Run Automated Tests

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m pytest -v

## Stop the Application

    docker compose down

## Current Limitations

Tasks are stored in memory and reset when
the application restarts.

## Project Status

Application development, automated testing
and containerization are complete.
CI/CD and monitoring integration are in progress.
