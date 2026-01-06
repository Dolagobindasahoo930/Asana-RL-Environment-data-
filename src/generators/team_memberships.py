import random

def assign_users_to_teams(conn, users, teams):
    for u in users:
        team = random.choice(teams)
        conn.execute(
            "INSERT INTO team_memberships VALUES (?, ?)",
            (u, team)
        )
    conn.commit()
