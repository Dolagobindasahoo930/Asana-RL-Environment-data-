import uuid
from datetime import datetime

def generate_organization(conn):
    org_id = str(uuid.uuid4())
    conn.execute(
        "INSERT INTO organizations VALUES (?, ?, ?, ?)",
        (org_id, "Acme SaaS Corp", "acme.com", datetime.utcnow().isoformat())
    )
    conn.commit()
    return org_id
