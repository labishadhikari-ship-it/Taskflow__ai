from typing import Dict, Any


def generate_easy_task():
    emails = [
        {"id": 0, "text": "Server down urgent", "expected": "urgent"},
        {"id": 1, "text": "Meeting at 2pm", "expected": "meeting"}
    ]

    return {
        "description": "Classify emails: urgent or meeting",
        "inbox": emails,
        "expected": emails
    }


def generate_medium_task():
    tasks = [
        {"id": "t1", "priority": "urgent"},
        {"id": "t2", "priority": "normal"}
    ]

    return {
        "description": "Schedule urgent tasks first",
        "tasks": tasks,
        "expected_order": ["t1", "t2"]
    }


def generate_hard_task():
    return {
        "description": "Optimize workflow order",
        "expected_order": ["check_email", "plan", "execute"]
    }


TASK_GENERATORS = {
    "easy": generate_easy_task,
    "medium": generate_medium_task,
    "hard": generate_hard_task
}