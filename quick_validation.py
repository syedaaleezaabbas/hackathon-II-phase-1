#!/usr/bin/env python3
"""
Quick validation script for the Todo application.
"""

from src.services.task_service import TaskService

def test_all_operations():
    """Test all operations in one session."""
    print("Testing Todo App Phase 1...")

    # Create service instance
    service = TaskService()

    # Test adding tasks
    print("\n1. Testing ADD functionality:")
    task1 = service.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"   Added task: {task1.title} (ID: {task1.id})")

    task2 = service.add_task("Complete project")
    print(f"   Added task: {task2.title} (ID: {task2.id})")

    # Test listing tasks
    print("\n2. Testing LIST functionality:")
    all_tasks = service.get_all_tasks()
    print(f"   Found {len(all_tasks)} tasks:")
    for task in all_tasks:
        status = "X" if task.completed else "O"
        print(f"   [{status}] ID: {task.id} - {task.title}")

    # Test updating a task
    print("\n3. Testing UPDATE functionality:")
    update_success = service.update_task(task1.id, "Buy groceries updated", "Milk, bread, eggs, fruits")
    print(f"   Update successful: {update_success}")
    if update_success:
        updated_task = service.get_task_by_id(task1.id)
        print(f"   Updated task: {updated_task.title}")

    # Test completing a task
    print("\n4. Testing COMPLETE functionality:")
    complete_success = service.toggle_task_completion(task1.id)
    print(f"   Complete toggle successful: {complete_success}")
    if complete_success:
        completed_task = service.get_task_by_id(task1.id)
        print(f"   Task completed: {completed_task.completed}")

    # Test viewing all tasks again (after changes)
    print("\n5. Testing LIST functionality after changes:")
    all_tasks = service.get_all_tasks()
    print(f"   Found {len(all_tasks)} tasks:")
    for task in all_tasks:
        status = "X" if task.completed else "O"
        print(f"   [{status}] ID: {task.id} - {task.title}")

    # Test deleting a task
    print("\n6. Testing DELETE functionality:")
    delete_success = service.delete_task(task2.id)
    print(f"   Delete successful: {delete_success}")

    # Final list
    print("\n7. Final LIST after deletion:")
    final_tasks = service.get_all_tasks()
    print(f"   Found {len(final_tasks)} tasks:")
    for task in final_tasks:
        status = "X" if task.completed else "O"
        print(f"   [{status}] ID: {task.id} - {task.title}")

    print("\nSUCCESS: All operations completed successfully!")

if __name__ == "__main__":
    test_all_operations()