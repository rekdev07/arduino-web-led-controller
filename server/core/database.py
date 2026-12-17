import sqlite3


class Database:
    connection: sqlite3.Connection | None
    cursor: sqlite3.Cursor | None

    def __init__(self, database):
        self.database = database

    def connect(self):
        self.connection = sqlite3.connect(self.database, autocommit=True)

        if self.connection:
            self.cursor = self.connection.cursor()

    def query(self, statement: str, values: tuple) -> list | None:
        if self.connection and self.cursor:
            self.cursor.execute(statement, values)

            return self.cursor.fetchall()

        return None

    def close(self):
        if self.connection and self.cursor:
            self.cursor.close()
            self.connection.close()
