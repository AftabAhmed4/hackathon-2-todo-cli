"""Command-line interface for the todo application."""

import argparse
import sys
from typing import List

from src.exceptions import TaskNotFoundError, ValidationError
from src.models.task import TaskStatus
from src.services.task_manager import TaskManager


class TodoCLI:
    """Command-line interface for the todo application."""

    def __init__(self):
        """Initialize CLI with task manager."""
        self.manager = TaskManager()

    def run(self, args: List[str] = None) -> int:
        """Run the CLI with the given arguments.

        Args:
            args: List of command-line arguments (default: sys.argv[1:])

        Returns:
            Exit code (0 for success, non-zero for error)
        """
        parser = self._create_parser()
        parsed_args = parser.parse_args(args)

        try:
            parsed_args.func(parsed_args)
            return 0
        except ValidationError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
        except TaskNotFoundError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1
        except Exception as e:
            print(f"Unexpected error: {e}", file=sys.stderr)
            return 1

    def _create_parser(self) -> argparse.ArgumentParser:
        """Create and configure the argument parser.

        Returns:
            Configured ArgumentParser instance
        """
        parser = argparse.ArgumentParser(prog="todo", description="A simple command-line todo application")

        subparsers = parser.add_subparsers(dest="command", required=True)

        # Add command
        add_parser = subparsers.add_parser("add", help="Add a new task")
        add_parser.add_argument("title", help="Task title")
        add_parser.add_argument("-d", "--description", default="", help="Task description")
        add_parser.set_defaults(func=self._handle_add)

        # List command
        list_parser = subparsers.add_parser("list", help="List all tasks")
        list_parser.set_defaults(func=self._handle_list)

        # Update command
        update_parser = subparsers.add_parser("update", help="Update a task")
        update_parser.add_argument("id", type=int, help="Task ID")
        update_parser.add_argument("-t", "--title", help="New title")
        update_parser.add_argument("-d", "--description", help="New description")
        update_parser.set_defaults(func=self._handle_update)

        # Delete command
        delete_parser = subparsers.add_parser("delete", help="Delete a task")
        delete_parser.add_argument("id", type=int, help="Task ID")
        delete_parser.set_defaults(func=self._handle_delete)

        # Complete command
        complete_parser = subparsers.add_parser("complete", help="Mark task as complete")
        complete_parser.add_argument("id", type=int, help="Task ID")
        complete_parser.set_defaults(func=self._handle_complete)

        # Incomplete command
        incomplete_parser = subparsers.add_parser("incomplete", help="Mark task as incomplete")
        incomplete_parser.add_argument("id", type=int, help="Task ID")
        incomplete_parser.set_defaults(func=self._handle_incomplete)

        return parser

    def _handle_add(self, args) -> None:
        """Handle add command.

        Args:
            args: Parsed command-line arguments
        """
        task = self.manager.add_task(args.title, args.description)
        print(f"Task {task.id} added: {task.title}")

    def _handle_list(self, args) -> None:
        """Handle list command.

        Args:
            args: Parsed command-line arguments
        """
        tasks = self.manager.get_all_tasks()
        if not tasks:
            print("No tasks found.")
            return

        print("\nTasks:")
        print("-" * 60)
        for task in tasks:
            status_symbol = "[x]" if task.status == TaskStatus.COMPLETE else "[ ]"
            print(f"{task.id}. {status_symbol} {task.title}")
            if task.description:
                print(f"   {task.description}")
        print("-" * 60)
        print(f"Total: {len(tasks)} task(s)")

    def _handle_update(self, args) -> None:
        """Handle update command.

        Args:
            args: Parsed command-line arguments
        """
        if not args.title and not args.description:
            print("Error: Must provide at least --title or --description", file=sys.stderr)
            return

        task = self.manager.update_task(args.id, args.title, args.description)
        print(f"Task {task.id} updated: {task.title}")

    def _handle_delete(self, args) -> None:
        """Handle delete command.

        Args:
            args: Parsed command-line arguments
        """
        self.manager.delete_task(args.id)
        print(f"Task {args.id} deleted")

    def _handle_complete(self, args) -> None:
        """Handle complete command.

        Args:
            args: Parsed command-line arguments
        """
        task = self.manager.toggle_status(args.id)
        print(f"Task {task.id} marked as complete: {task.title}")

    def _handle_incomplete(self, args) -> None:
        """Handle incomplete command.

        Args:
            args: Parsed command-line arguments
        """
        task = self.manager.toggle_status(args.id)
        print(f"Task {task.id} marked as incomplete: {task.title}")


def main():
    """Entry point for the application."""
    cli = TodoCLI()
    sys.exit(cli.run())


if __name__ == "__main__":
    main()
