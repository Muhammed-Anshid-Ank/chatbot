import sqlite3


class Database:

    def __init__(
        self,
        db_path
    ):

        self.conn = sqlite3.connect(
            db_path
        )

        self.cursor = self.conn.cursor()

    def get_all_knowledge(self):

        self.cursor.execute(
            """
            SELECT
                topic,
                question,
                answer
            FROM knowledge
            """
        )

        return self.cursor.fetchall()

    def add_knowledge(
        self,
        topic,
        question,
        answer
    ):

        self.cursor.execute(
            """
            INSERT INTO knowledge
            (
                topic,
                question,
                answer
            )
            VALUES (?, ?, ?)
            """,
            (
                topic,
                question,
                answer
            )
        )

        self.conn.commit()