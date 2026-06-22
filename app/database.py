import sqlite3
from contextlib import contextmanager

sqlite_file_name = "school.db"

@contextmanager
def get_connection():
    connection = sqlite3.connect(sqlite_file_name)
    connection.row_factory = sqlite3.Row
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()

def create_table():
    with get_connection() as connection:
        connection.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                email TEXT NOT NULL,
                country TEXT NOT NULL,
                id_number INTEGER NOT NULL
            )
        ''')

def add_student(name, email, country, age, id_number):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO students (name, email, country, age, id_number) VALUES (?, ?, ?, ?, ?)',
            (name, email, country, age, id_number),
        )

def get_students():
    with get_connection() as connection:
        rows = connection.execute('SELECT * FROM students').fetchall()
        return [dict(row) for row in rows]

def delete_student(student_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM students WHERE id = ?', (student_id,))
