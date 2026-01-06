import uuid
from faker import Faker
from datetime import datetime

fake = Faker()

def generate_users(conn, n=200):
    users = []
    for _ in range(n):
        uid = str(uuid.uuid4())
        name = fake.name()
        email = name.lower().replace(" ", ".") + "@acme.com"
        conn.execute(
            "INSERT INTO users VALUES (?, ?, ?, ?, ?)",
            (uid, name, email, "individual_contributor", datetime.utcnow().isoformat())
        )
        users.append(uid)
    conn.commit()
    return users
