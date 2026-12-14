import logging
import json
import os
from datetime import datetime, timezone

from flask import Flask, jsonify, request

app = Flask(__name__)
tasks = {} 

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s"
)

logger = logging.getLogger("taskflow")


def log_event(level, event, **details):
    message = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "level": logging.getLevelName(level),
        "service": "taskflow",
        "event": event,
        **details
    }
    logger.log(level, json.dumps(message))


@app.get("/health")
def health():
    log_event(logging.INFO, "health_check")
    return jsonify({
        "status": "healthy",
        "service": "TaskFlow",
        "version": "1.0.0"
    }), 200
@app.get("/tasks")
def get_tasks():
    log_event(logging.INFO, "tasks_retrieved",
              count=len(tasks))
    return jsonify(list(tasks.values())), 200


@app.post("/tasks")
def create_task():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        log_event(logging.WARNING, "invalid_request")
        return jsonify({"error": "Invalid JSON"}), 400

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        log_event(logging.WARNING, "invalid_task_title")
        return jsonify({"error": "Title is required"}), 400

    task_id = max(tasks, default=0) + 1

    task = {
        "id": task_id,
        "title": title.strip(),
        "completed": False
    }

    tasks[task_id] = task

    log_event(logging.INFO, "task_created",
              task_id=task_id)

    return jsonify(task), 201


@app.patch("/tasks/<int:task_id>")
def complete_task(task_id):
    if task_id not in tasks:
        log_event(logging.WARNING, "task_not_found",
                  task_id=task_id)
        return jsonify({"error": "Task not found"}), 404

    tasks[task_id]["completed"] = True

    log_event(logging.INFO, "task_completed",
              task_id=task_id)

    return jsonify(tasks[task_id]), 200


@app.errorhandler(500)
def internal_error(error):
    log_event(logging.ERROR, "internal_server_error")
    return jsonify({"error": "Internal server error"}), 500





import time
from flask import Response, g
from prometheus_client import (
    Counter, Histogram, generate_latest,
    CONTENT_TYPE_LATEST
)

REQUEST_COUNT = Counter(
    "taskflow_http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"]
)

REQUEST_DURATION = Histogram(
    "taskflow_http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["method", "endpoint"]
)

ERROR_COUNT = Counter(
    "taskflow_http_errors_total",
    "Total HTTP error responses",
    ["status"]
)


@app.before_request
def start_timer():
    g.start_time = time.perf_counter()


@app.after_request
def record_metrics(response):
    if request.path == "/metrics":
        return response

    endpoint = (
        request.url_rule.rule
        if request.url_rule else "unmatched"
    )

    REQUEST_COUNT.labels(
        request.method,
        endpoint,
        str(response.status_code)
    ).inc()

    REQUEST_DURATION.labels(
        request.method,
        endpoint
    ).observe(time.perf_counter() - g.start_time)

    if response.status_code >= 400:
        ERROR_COUNT.labels(
            str(response.status_code)
        ).inc()

    return response


@app.get("/metrics")
def metrics():
    return Response(
        generate_latest(),
        content_type=CONTENT_TYPE_LATEST
    )


if __name__ == "__main__":
    log_event(logging.INFO, "application_started")
    app.run(
        host="127.0.0.1",
        port=int(os.getenv("PORT", "8000")),
        debug=False
    )
