I built a small command-line project manager in Python. It lets you keep track of users, projects and tasks, and saves everything to JSON files, so there's no database. The code is split across three files: main.py for the commands, models.py for the User, Project and Task classes, and storage.py for loading and saving. It uses argparse for the commands and the rich package for tables in the terminal.

A user owns projects, and a project holds tasks. Instead of IDs, everything is linked by name (a project stores its owner's name, a task stores its project's title), which keeps the JSON easy to read and the commands short to type. The downside is that names must be unique, and renaming something later would mean updating every reference to it.

There are seven commands: add-user, list-users, add-project, list-projects, add-task, list-tasks and complete-task. Each one loads the data, checks that the user or project it depends on exists, makes the change, saves, and prints a message. Validation is minimal, so a badly formatted date or email won't be caught. If a JSON file is missing or broken, the loader just returns an empty list, so the tool never crashes on a fresh start.

The project meets the assignment requirements: subcommands with argparse, three classes with __init__, __str__ and to_dict(), JSON persistence with try/except, an external package (rich), the __main__ guard, and a requirements.txt. The README covers installation, the commands, an example session and the JSON format.

Possible next steps are update and delete commands (with cascading deletes), filters by status or due date, a command that shows a project with its tasks, and a pytest suite.
