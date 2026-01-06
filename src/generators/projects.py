import uuid
from datetime import datetime

PROJECT_TYPES = ["sprint", "marketing", "ops"]

def generate_projects(conn, teams):
    projects = []
    for t in teams:
        for ptype in PROJECT_TYPES:
            pid = str(uuid.uuid4())
            conn.execute(
                "INSERT INTO projects VALUES (?, ?, ?, ?, ?)",
                (pid, t, f"{ptype.title()} Project", ptype, datetime.utcnow().isoformat())
            )
            projects.append(pid)
    conn.commit()
    return projects
