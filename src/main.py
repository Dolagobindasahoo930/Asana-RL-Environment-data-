print("🔥 main.py started")

try:
    import os
    from dotenv import load_dotenv
    from utils.database import get_connection
    from generators.organizations import generate_organization
    from generators.teams import generate_teams
    from generators.users import generate_users
    from generators.team_memberships import assign_users_to_teams
    from generators.projects import generate_projects
    from generators.sections import generate_sections
    from generators.tasks import generate_tasks

    load_dotenv()

    db_path = os.getenv("DB_PATH")
    print("DB_PATH =", db_path)

    conn = get_connection(db_path)

    with open("schema.sql") as f:
        conn.executescript(f.read())

    org_id = generate_organization(conn)
    print("✔ Organization created")

    teams = generate_teams(conn, org_id)
    print("✔ Teams created")

    users = generate_users(conn)
    print("✔ Users created")

    assign_users_to_teams(conn, users, teams)
    print("✔ Team memberships created")

    projects = generate_projects(conn, teams)
    print("✔ Projects created")

    sections = generate_sections(conn, projects)
    print("✔ Sections created")

    generate_tasks(conn, projects, sections, users)
    print("✔ Tasks created")

    print("✅ Asana seed database generated successfully")

except Exception as e:
    print("❌ ERROR:", e)
