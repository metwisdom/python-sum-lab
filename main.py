import argparse
from rich.console import Console
from rich.table import Table

from storage import load, save
from models import User, Project, Task

console = Console()


def add_user(args):
    users = load("users")
    user_exists = False
    for user in users:
        if user["name"] == args.name:
            user_exists = True
            break

    if user_exists:
        console.print(f"[red]User '{args.name}' already exists[/red]")
        return

    user = User(args.name, args.email)
    users.append(user.to_dict())
    save("users", users)
    console.print(f"[green]✓ Added[/green] {user}")


def list_users(args):
    users = load("users")
    if not users:
        console.print("[yellow]No users yet.[/yellow]")
        return

    table = Table(title="Users")
    table.add_column("Name")
    table.add_column("Email")
    for user in users:
        email = user["email"] or "—"
        table.add_row(user["name"], email)
    console.print(table)


def add_project(args):
    users = load("users")
    user_exists = False
    for user in users:
        if user["name"] == args.user:
            user_exists = True
            break

    if not user_exists:
        console.print(f"[red]User '{args.user}' not found[/red]")
        return

    projects = load("projects")
    for existing_project in projects:
        if existing_project["title"] == args.title:
            console.print(f"[red]Project '{args.title}' already exists[/red]")
            return

    project = Project(args.title, args.user, args.description, args.due_date or "")
    projects.append(project.to_dict())
    save("projects", projects)
    console.print(f"[green]✓ Added[/green] {project}")


def list_projects(args):
    projects = load("projects")
    if args.user:
        matching_projects = []
        for project in projects:
            if project["user"] == args.user:
                matching_projects.append(project)
        projects = matching_projects

    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    table = Table(title="Projects")
    table.add_column("Title")
    table.add_column("Owner")
    table.add_column("Due")
    for project in projects:
        due_date = project["due_date"] or "—"
        table.add_row(project["title"], project["user"], due_date)
    console.print(table)


def add_task(args):
    projects = load("projects")
    project_exists = False
    for project in projects:
        if project["title"] == args.project:
            project_exists = True
            break

    if not project_exists:
        console.print(f"[red]Project '{args.project}' not found[/red]")
        return

    if args.assigned_to:
        users = load("users")
        assignee_exists = False
        for user in users:
            if user["name"] == args.assigned_to:
                assignee_exists = True
                break

        if not assignee_exists:
            console.print(f"[red]User '{args.assigned_to}' not found[/red]")
            return

    tasks = load("tasks")
    for existing_task in tasks:
        if (
            existing_task["project"] == args.project
            and existing_task["title"] == args.title
        ):
            console.print(
                f"[red]Task '{args.title}' already exists in project "
                f"'{args.project}'[/red]"
            )
            return

    task = Task(args.title, args.project, assigned_to=args.assigned_to or "")
    tasks.append(task.to_dict())
    save("tasks", tasks)
    console.print(f"[green]✓ Added[/green] {task}")


def list_tasks(args):
    tasks = load("tasks")
    matching_tasks = []
    for task in tasks:
        if task["project"] == args.project:
            matching_tasks.append(task)

    if not matching_tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    table = Table(title=f"Tasks — {args.project}")
    table.add_column("Title")
    table.add_column("Status")
    table.add_column("Assigned to")
    for task in matching_tasks:
        assigned_to = task["assigned_to"] or "—"
        table.add_row(task["title"], task["status"], assigned_to)
    console.print(table)


def complete_task(args):
    tasks = load("tasks")
    matching_tasks = []
    for task in tasks:
        if task["title"] == args.task and task["project"] == args.project:
            matching_tasks.append(task)

    if not matching_tasks:
        console.print(
            f"[red]Task '{args.task}' not found in project '{args.project}'[/red]"
        )
        return
    if len(matching_tasks) > 1:
        console.print(
            f"[red]Multiple tasks named '{args.task}' found in project "
            f"'{args.project}'; no task was completed[/red]"
        )
        return

    matching_tasks[0]["status"] = "done"
    save("tasks", tasks)
    console.print(f"[green]✓ Completed[/green] {args.task}")


def build_parser():
    parser = argparse.ArgumentParser(prog="pm", description="Project Manager")
    sub = parser.add_subparsers(dest="command", required=True)

    user_parser = sub.add_parser("add-user")
    user_parser.add_argument("--name", required=True)
    user_parser.add_argument("--email", default="")

    sub.add_parser("list-users")

    project_parser = sub.add_parser("add-project")
    project_parser.add_argument("--user", required=True)
    project_parser.add_argument("--title", required=True)
    project_parser.add_argument("--description", default="")
    project_parser.add_argument("--due-date", default="")

    project_list_parser = sub.add_parser("list-projects")
    project_list_parser.add_argument("--user")

    task_parser = sub.add_parser("add-task")
    task_parser.add_argument("--project", required=True)
    task_parser.add_argument("--title", required=True)
    task_parser.add_argument("--assigned-to", default="")

    task_list_parser = sub.add_parser("list-tasks")
    task_list_parser.add_argument("--project", required=True)

    complete_task_parser = sub.add_parser("complete-task")
    complete_task_parser.add_argument("--project", required=True)
    complete_task_parser.add_argument("--task", required=True)

    return parser


def main():
    args = build_parser().parse_args()
    if args.command == "add-user":
        add_user(args)
    elif args.command == "list-users":
        list_users(args)
    elif args.command == "add-project":
        add_project(args)
    elif args.command == "list-projects":
        list_projects(args)
    elif args.command == "add-task":
        add_task(args)
    elif args.command == "list-tasks":
        list_tasks(args)
    elif args.command == "complete-task":
        complete_task(args)


if __name__ == "__main__":
    main()
