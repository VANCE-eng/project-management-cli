import argparse

from rich.console import Console
from rich.table import Table

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data


console = Console()


def build_parser():
    """Create the command-line argument parser."""

    parser = argparse.ArgumentParser(
        description="Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # USER COMMANDS

    add_user = subparsers.add_parser(
        "add-user",
        help="Add a new user"
    )
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", required=True)

    subparsers.add_parser(
        "list-users",
        help="Display all users"
    )

    update_user = subparsers.add_parser(
        "update-user",
        help="Update an existing user"
    )
    update_user.add_argument("--user-id", type=int, required=True)
    update_user.add_argument("--name")
    update_user.add_argument("--email")

    # PROJECT COMMANDS

    add_project = subparsers.add_parser(
        "add-project",
        help="Create a new project"
    )
    add_project.add_argument("--user-id", type=int, required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", required=True)
    add_project.add_argument("--due-date", required=True)

    subparsers.add_parser(
        "list-projects",
        help="Display all projects"
    )

    update_project = subparsers.add_parser(
        "update-project",
        help="Update an existing project"
    )
    update_project.add_argument("--project-id", type=int, required=True)
    update_project.add_argument("--title")
    update_project.add_argument("--description")
    update_project.add_argument("--due-date")

    # TASK COMMANDS

    add_task = subparsers.add_parser(
        "add-task",
        help="Add a task to a project"
    )
    add_task.add_argument("--project-id", type=int, required=True)
    add_task.add_argument("--title", required=True)
    add_task.add_argument("--assigned-to", type=int, required=True)

    subparsers.add_parser(
        "list-tasks",
        help="Display all tasks"
    )

    complete_task = subparsers.add_parser(
        "complete-task",
        help="Mark a task as completed"
    )
    complete_task.add_argument("--task-id", type=int, required=True)

    update_task = subparsers.add_parser(
        "update-task",
        help="Update an existing task"
    )
    update_task.add_argument("--task-id", type=int, required=True)
    update_task.add_argument("--title")
    update_task.add_argument(
        "--status",
        choices=["Pending", "Completed"]
    )
    update_task.add_argument("--assigned-to", type=int)

    return parser


def main(argv=None):
    """Load saved data and execute the requested command."""

    try:
        load_data()
    except (ValueError, OSError, KeyError, TypeError) as error:
        console.print(f"[red]Database error: {error}[/red]")
        return

    parser = build_parser()
    args = parser.parse_args(argv)

    console.print(
        "[bold green]Project Management CLI[/bold green]"
    )

    # ADD USER
    if args.command == "add-user":
        try:
            user = User(args.name, args.email)
            save_data()
            console.print(f"[green]User added: {user}[/green]")
        except (ValueError, OSError) as error:
            console.print(f"[red]Error: {error}[/red]")

    # LIST USERS
    elif args.command == "list-users":
        users = User.get_all_users()

        if not users:
            console.print("[yellow]No users found.[/yellow]")
            return

        table = Table(title="Registered Users")
        table.add_column("ID", style="cyan")
        table.add_column("Name", style="green")
        table.add_column("Email", style="blue")

        for user in users:
            table.add_row(
                str(user.user_id),
                user.name,
                user.email
            )

        console.print(table)

    # UPDATE USER
    elif args.command == "update-user":
        user = next(
            (
                user for user in User.get_all_users()
                if user.user_id == args.user_id
            ),
            None
        )

        if user is None:
            console.print("[red]User not found.[/red]")
            return

        if args.name is None and args.email is None:
            console.print(
                "[yellow]Provide --name or --email to update.[/yellow]"
            )
            return

        try:
            if args.name is not None:
                user.name = args.name

            if args.email is not None:
                user.email = args.email

            save_data()
            console.print(f"[green]User updated: {user}[/green]")

        except (ValueError, OSError) as error:
            console.print(f"[red]Error: {error}[/red]")

    # ADD PROJECT
    elif args.command == "add-project":
        try:
            owner = next(
                (
                    user for user in User.get_all_users()
                    if user.user_id == args.user_id
                ),
                None
            )

            if owner is None:
                console.print("[red]User not found.[/red]")
                return

            project = Project(
                args.title,
                args.description,
                args.due_date,
                owner
            )

            save_data()
            console.print(f"[green]Project added: {project}[/green]")

        except (ValueError, OSError) as error:
            console.print(f"[red]Error: {error}[/red]")

    # LIST PROJECTS
    elif args.command == "list-projects":
        projects = Project.get_all_projects()

        if not projects:
            console.print("[yellow]No projects found.[/yellow]")
            return

        table = Table(title="Projects")
        table.add_column("ID", style="cyan")
        table.add_column("Title", style="green")
        table.add_column("Description")
        table.add_column("Due Date")
        table.add_column("Owner", style="blue")

        for project in projects:
            table.add_row(
                str(project.project_id),
                project.title,
                project.description,
                project.due_date,
                project.owner.name
            )

        console.print(table)

    # UPDATE PROJECT
    elif args.command == "update-project":
        project = next(
            (
                project for project in Project.get_all_projects()
                if project.project_id == args.project_id
            ),
            None
        )

        if project is None:
            console.print("[red]Project not found.[/red]")
            return

        updates = {
            "title": args.title,
            "description": args.description,
            "due_date": args.due_date
        }

        if all(value is None for value in updates.values()):
            console.print(
                "[yellow]Provide a field to update.[/yellow]"
            )
            return

        try:
            if args.title is not None:
                project.title = args.title

            if args.description is not None:
                project.description = args.description

            if args.due_date is not None:
                project.due_date = args.due_date

            save_data()
            console.print(
                f"[green]Project updated: {project}[/green]"
            )

        except (ValueError, OSError) as error:
            console.print(f"[red]Error: {error}[/red]")

    # ADD TASK
    elif args.command == "add-task":
        try:
            project = next(
                (
                    project for project in Project.get_all_projects()
                    if project.project_id == args.project_id
                ),
                None
            )

            assigned_user = next(
                (
                    user for user in User.get_all_users()
                    if user.user_id == args.assigned_to
                ),
                None
            )

            if project is None:
                console.print("[red]Project not found.[/red]")
                return

            if assigned_user is None:
                console.print("[red]Assigned user not found.[/red]")
                return

            task = Task(args.title, assigned_user)
            project.add_task(task)

            save_data()
            console.print(f"[green]Task added: {task}[/green]")

        except (ValueError, OSError) as error:
            console.print(f"[red]Error: {error}[/red]")

    # LIST TASKS
    elif args.command == "list-tasks":
        tasks = Task.get_all_tasks()

        if not tasks:
            console.print("[yellow]No tasks found.[/yellow]")
            return

        table = Table(title="Tasks")
        table.add_column("ID", style="cyan")
        table.add_column("Title", style="green")
        table.add_column("Status")
        table.add_column("Assigned To")
        table.add_column("Project ID")

        for task in tasks:
            table.add_row(
                str(task.task_id),
                task.title,
                task.status,
                task.assigned_to.name,
                str(task.project_id)
            )

        console.print(table)

    # COMPLETE TASK
    elif args.command == "complete-task":
        task = next(
            (
                task for task in Task.get_all_tasks()
                if task.task_id == args.task_id
            ),
            None
        )

        if task is None:
            console.print("[red]Task not found.[/red]")
            return

        try:
            task.mark_complete()
            save_data()

            console.print(
                f"[green]Task completed: {task.title}[/green]"
            )
        except OSError as error:
            console.print(f"[red]Database error: {error}[/red]")

    # UPDATE TASK
    elif args.command == "update-task":
        task = next(
            (
                task for task in Task.get_all_tasks()
                if task.task_id == args.task_id
            ),
            None
        )

        if task is None:
            console.print("[red]Task not found.[/red]")
            return

        if (
            args.title is None
            and args.status is None
            and args.assigned_to is None
        ):
            console.print(
                "[yellow]Provide a field to update.[/yellow]"
            )
            return

        try:
            if args.title is not None:
                task.title = args.title

            if args.status is not None:
                task.status = args.status

            if args.assigned_to is not None:
                assigned_user = next(
                    (
                        user for user in User.get_all_users()
                        if user.user_id == args.assigned_to
                    ),
                    None
                )

                if assigned_user is None:
                    console.print("[red]User not found.[/red]")
                    return

                task.assigned_to = assigned_user

            save_data()
            console.print(
                f"[green]Task updated: {task}[/green]"
            )

        except (ValueError, OSError) as error:
            console.print(f"[red]Error: {error}[/red]")


if __name__ == "__main__":
    main()
