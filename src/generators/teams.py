import uuid

TEAM_TYPES = ["Engineering", "Marketing", "Operations"]

def generate_teams(conn, org_id):
    teams = []
    for t in TEAM_TYPES:
        tid = str(uuid.uuid4())
        conn.execute(
            "INSERT INTO teams VALUES (?, ?, ?, ?)",
            (tid, org_id, f"{t} Team", t.lower())
        )
        teams.append(tid)
    conn.commit()
    return teams
