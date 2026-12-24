import sqlite3

from database import DB_PATH, init_db, add_request


SAMPLE_REQUESTS = [
    (
        "Olivia Bennett",
        "olivia@example.com",
        "New project",
        "I would like to discuss a new website project."
    ),
    (
        "James Wilson",
        "james@example.com",
        "Support",
        "I need help with an existing project."
    ),
    (
        "Emma Davis",
        "emma@example.com",
        "Partnership",
        "I am interested in a potential partnership."
    )
]


def seed_database():
    init_db()

    with sqlite3.connect(DB_PATH) as conn:
        count = conn.execute(
            "SELECT COUNT(*) FROM requests"
        ).fetchone()[0]

    if count > 0:
        print("Database already contains requests.")
        return

    for sample in SAMPLE_REQUESTS:
        add_request(*sample)

    print("Sample requests added successfully.")


if __name__ == "__main__":
    seed_database()
