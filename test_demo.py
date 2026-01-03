"""Demo script to test all Todo CLI functionality in a single session."""

from src.cli.main import TodoCLI


def main():
    """Run demo of all CLI commands."""
    cli = TodoCLI()

    print("=" * 60)
    print("Todo CLI Application Demo")
    print("=" * 60)

    # 1. Add tasks
    print("\n1. Adding tasks...")
    print("-" * 60)
    cli.run(["add", "Buy groceries", "-d", "Milk, eggs, bread"])
    cli.run(["add", "Complete project documentation", "-d", "Update README and add examples"])
    cli.run(["add", "Write tests"])
    cli.run(["add", "Fix bugs"])

    # 2. List all tasks
    print("\n2. Listing all tasks...")
    print("-" * 60)
    cli.run(["list"])

    # 3. Mark task as complete
    print("\n3. Marking task 1 as complete...")
    print("-" * 60)
    cli.run(["complete", "1"])

    # 4. List tasks after marking complete
    print("\n4. Listing tasks after marking complete...")
    print("-" * 60)
    cli.run(["list"])

    # 5. Update a task
    print("\n5. Updating task 2...")
    print("-" * 60)
    cli.run(["update", "2", "-t", "Complete project docs", "-d", "Update README and add usage examples"])

    # 6. Mark another task as complete
    print("\n6. Marking task 3 as complete...")
    print("-" * 60)
    cli.run(["complete", "3"])

    # 7. List tasks after updates
    print("\n7. Listing tasks after updates...")
    print("-" * 60)
    cli.run(["list"])

    # 8. Delete a task
    print("\n8. Deleting task 4...")
    print("-" * 60)
    cli.run(["delete", "4"])

    # 9. List final tasks
    print("\n9. Final task list...")
    print("-" * 60)
    cli.run(["list"])

    # 10. Test error handling - empty title
    print("\n10. Testing error handling - empty title...")
    print("-" * 60)
    cli.run(["add", ""])

    # 11. Test error handling - non-existent task
    print("\n11. Testing error handling - non-existent task...")
    print("-" * 60)
    cli.run(["delete", "99"])

    # 12. Test marking task as incomplete
    print("\n12. Marking task 1 as incomplete...")
    print("-" * 60)
    cli.run(["incomplete", "1"])

    # 13. Final list
    print("\n13. Final task list...")
    print("-" * 60)
    cli.run(["list"])

    print("\n" + "=" * 60)
    print("Demo complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
