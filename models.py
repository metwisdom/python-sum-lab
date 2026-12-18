"""User, Project, and Task classes."""


class User:
    def __init__(self, name, email=""):
        self.name = name
        self.email = email

    def __str__(self):
        return f"{self.name} <{self.email or 'no email'}>"

    def to_dict(self):
        return {"name": self.name, "email": self.email}


class Project:
    def __init__(self, title, user, description="", due_date=""):
        self.title = title
        self.user = user
        self.description = description
        self.due_date = due_date

    def __str__(self):
        return f"{self.title} (owner: {self.user}, due: {self.due_date or '—'})"

    def to_dict(self):
        return {
            "title": self.title,
            "user": self.user,
            "description": self.description,
            "due_date": self.due_date,
        }


class Task:
    def __init__(self, title, project, status="todo", assigned_to=""):
        self.title = title
        self.project = project
        self.status = status
        self.assigned_to = assigned_to

    def __str__(self):
        return f"{self.title} [{self.status}] → {self.assigned_to or '—'}"

    def to_dict(self):
        return {
            "title": self.title,
            "project": self.project,
            "status": self.status,
            "assigned_to": self.assigned_to,
        }
