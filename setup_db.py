import sqlite3

conn = sqlite3.connect(
    "data/knowledge.db"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS knowledge(
    id INTEGER PRIMARY KEY,
    topic TEXT,
    question TEXT,
    answer TEXT
)
""")

knowledge = [

(
    "python",
    "What is Python",
    "Python is a high-level programming language."
),

(
    "python",
    "Who created Python",
    "Python was created by Guido van Rossum."
),

(
    "python",
    "How does Python work",
    "Python executes code through an interpreter."
),

(
    "python",
    "What are Python functions",
    "Functions are reusable blocks of code."
),

(
    "django",
    "What is Django",
    "Django is a Python web framework."
),

(
    "django",
    "Who created Django",
    "Django was originally created by Adrian Holovaty and Simon Willison."
)

]

cursor.executemany(
    """
    INSERT INTO knowledge
    (
        topic,
        question,
        answer
    )
    VALUES (?, ?, ?)
    """,
    knowledge
)

conn.commit()

conn.close()