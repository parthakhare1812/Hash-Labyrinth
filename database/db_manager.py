import sqlite3


class CollisionDatabase:

    def __init__(self):

        self.connection = sqlite3.connect(
            "database/collections.db"
        )

        self.cursor = self.connection.cursor()

        self.create_table()

    def create_table(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS collisions(

            hash TEXT,
            frequency INTEGER

        )

        """)

        self.connection.commit()

    def insert_hash(self, hash_value):

        self.cursor.execute("""

        INSERT INTO collisions(hash, frequency)
        VALUES(?, ?)

        """, (hash_value, 1))

        self.connection.commit()