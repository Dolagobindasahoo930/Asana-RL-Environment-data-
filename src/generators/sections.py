import uuid

DEFAULT_SECTIONS = ["To Do", "In Progress", "Done"]

def generate_sections(conn, projects):
    sections = {}
    for p in projects:
        sections[p] = []
        for s in DEFAULT_SECTIONS:
            sid = str(uuid.uuid4())
            conn.execute(
                "INSERT INTO sections VALUES (?, ?, ?)",
                (sid, p, s)
            )
            sections[p].append(sid)
    conn.commit()
    return sections
