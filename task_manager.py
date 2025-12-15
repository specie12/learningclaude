#!/usr/bin/env python3
"""
Simple Task Manager CLI
A command-line tool to manage your tasks.
"""

import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"


def load_tasks():
    """Load tasks from JSON file."""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)


def add_task(description):
    """Add a new task."""
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "description": description,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"✓ Task added: {description}")


def list_tasks():
    """List all active (incomplete) tasks."""
    tasks = load_tasks()
    active_tasks = [t for t in tasks if not t["completed"]]

    if not active_tasks:
        print("No active tasks!")
        return

    print("\nActive Tasks:")
    print("-" * 50)
    for task in active_tasks:
        print(f"[{task['id']}] {task['description']}")
    print()


def complete_task(task_id):
    """Mark a task as completed."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            task["completed_at"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"✓ Task {task_id} marked as completed!")
            return
    print(f"✗ Task {task_id} not found!")


def list_history():
    """List all completed tasks with completion dates."""
    tasks = load_tasks()
    completed_tasks = [t for t in tasks if t["completed"]]

    if not completed_tasks:
        print("No completed tasks yet!")
        return

    print("\nCompleted Tasks:")
    print("-" * 50)
    for task in completed_tasks:
        completed_date = task.get("completed_at", "Unknown")
        # Format the date nicely if it's in ISO format
        try:
            dt = datetime.fromisoformat(completed_date)
            completed_date = dt.strftime("%Y-%m-%d %H:%M")
        except (ValueError, AttributeError):
            pass
        print(f"[{task['id']}] {task['description']}")
        print(f"     Completed: {completed_date}")
    print()


def show_help():
    """Display help information."""
    print("""
Task Manager CLI

Usage:
    python task_manager.py add <description>    - Add a new task
    python task_manager.py list                  - List all active tasks
    python task_manager.py complete <id>         - Mark task as completed
    python task_manager.py history               - List completed tasks with dates
    python task_manager.py help                  - Show this help message

Examples:
    python task_manager.py add "Buy groceries"
    python task_manager.py list
    python task_manager.py complete 1
    python task_manager.py history
    """)


def main():
    """Main entry point."""
    import sys

    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a task description")
            return
        description = " ".join(sys.argv[2:])
        add_task(description)

    elif command == "list":
        list_tasks()

    elif command == "complete":
        if len(sys.argv) < 3:
            print("✗ Error: Please provide a task ID")
            return
        try:
            task_id = int(sys.argv[2])
            complete_task(task_id)
        except ValueError:
            print("✗ Error: Task ID must be a number")

    elif command == "history":
        list_history()

    elif command == "help":
        show_help()

    else:
        print(f"✗ Unknown command: {command}")
        show_help()


if __name__ == "__main__":
    main()
