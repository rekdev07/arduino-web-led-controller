from .database import Database


class Preferences:
    def __init__(self, database: Database):
        self.database = database

    def store_or_update(self, key: str, value: str):
        self.database.query(
            "INSERT OR REPLACE INTO preferences VALUES ((SELECT id FROM preferences WHERE key=?), ?, ?)",
            (key, key, value)
        )

    def retrieve(self, key: str):
        results = self.database.query(
            "SELECT value FROM preferences WHERE key = ? LIMIT 1",
            (key,)
        )

        if results:
            return results[0][0]

        return None
