import sqlite3
from contextlib import closing

DATABASE_NAME = "stock.db"


def initialize_database():
    """Create the equipment table if required."""

    with closing(sqlite3.connect(DATABASE_NAME)) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS equipment (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                quantity INTEGER NOT NULL
                    CHECK (quantity >= 0)
            )
        """)

        connection.commit()


def add_equipment(name, quantity):
    """Store a new equipment record."""

    with closing(sqlite3.connect(DATABASE_NAME)) as connection:
        connection.execute("""
            INSERT INTO equipment (name, quantity)
            VALUES (?, ?)
        """, (name, quantity))

        connection.commit()


def get_equipment():
    """Retrieve all equipment records by name."""

    with closing(sqlite3.connect(DATABASE_NAME)) as connection:
        cursor = connection.execute("""
            SELECT name, quantity
            FROM equipment
            ORDER BY name
        """)

        return cursor.fetchall()
