import uuid, random
from datetime import datetime, timedelta

def generate_tasks(conn, projects, sections, users):
    for p in projects:
        for _ in range(40):
            tid = str(uuid.uuid4())
            assignee = random.choice(users + [None]*2)
            created = datetime.utcnow() - timedelta(days=random.randint(1, 120))
            completed = random.random() < 0.65
            completed_at = created + timedelta(days=random.randint(1, 14)) if completed else None

            conn.execute("""
                INSERT INTO tasks VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                tid,
                p,
                random.choice(sections[p]),
                assignee,
                "Implement feature update",
                (created + timedelta(days=7)).date().isoformat(),
                int(completed),
                created.isoformat(),
                completed_at.isoformat() if completed_at else None
            ))
    conn.commit()
