import sqlite3
from pprint import pprint

DB_PATH = "output/asana_simulation.sqlite"

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

print("\n📊 BENCHMARK METRICS FROM ASANA SIMULATION\n")

queries = {
    "Total tasks": "SELECT COUNT(*) FROM tasks;",
    "Total projects": "SELECT COUNT(DISTINCT project_id) FROM tasks;",
    "Completion rate (%)": """
        SELECT ROUND(100.0 * SUM(completed) / COUNT(*), 2)
        FROM tasks;
    """,
    "Unassigned tasks (%)": """
        SELECT ROUND(
            100.0 * COUNT(*) / (SELECT COUNT(*) FROM tasks), 2
        )
        FROM tasks
        WHERE assignee_id IS NULL;
    """,
    "Average cycle time (days)": """
        SELECT ROUND(
            AVG(julianday(completed_at) - julianday(created_at)), 2
        )
        FROM tasks
        WHERE completed = 1;
    """,
    "Average tasks per project": """
        SELECT ROUND(AVG(task_count), 2)
        FROM (
            SELECT COUNT(*) AS task_count
            FROM tasks
            GROUP BY project_id
        );
    """
}

results = {}

for name, query in queries.items():
    cur.execute(query)
    value = cur.fetchone()[0]
    results[name] = value
    print(f"{name}: {value}")

conn.close()

print("\n✅ Benchmark extraction complete\n")
