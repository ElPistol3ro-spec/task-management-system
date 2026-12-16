from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int) or isinstance(index, bool):
        raise ValueError("Task index must be an integer.")
    if index < 1 or index > len(tasks):
        raise IndexError("Invalid task index.")

    tasks[index - 1]["completed"] = True
    print("Task marked as complete!")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [(i, task) for i, task in enumerate(tasks, start=1) if not task["completed"]]
    if not pending:
        print("No pending tasks.")
        return

    for i, task in pending:
        print(f"{i}. {task['title']} - {task['description']} (Due: {task['due_date']})")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if not tasks:
        return 0.0
    completed_count = sum(1 for task in tasks if task["completed"])
    progress = (completed_count / len(tasks)) * 100
    return progress

