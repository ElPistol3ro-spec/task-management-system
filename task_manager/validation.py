from datetime import datetime

def validate_task_title(title):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title cannot be empty.")
    
    return True

def validate_task_description(description):
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Task description cannot be empty.")
    
    return True

def validate_due_date(due_date):
    if not isinstance(due_date, str):
        raise ValueError("Due date cannot be empty.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid due date format. Please use YYYY-MM-DD.")
    return True