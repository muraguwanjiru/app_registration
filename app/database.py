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

def create_tables():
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
        
        connection.execute('''
            CREATE TABLE IF NOT EXISTS teachers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                department TEXT NOT NULL,
                office_number TEXT NOT NULL,
                years_experience INTEGER NOT NULL
            )
        ''')
        
        connection.execute('''
            CREATE TABLE IF NOT EXISTS courses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                title TEXT NOT NULL,
                credits INTEGER NOT NULL,
                department TEXT NOT NULL,
                teacher_id INTEGER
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

def get_student_by_id(student_id):
    with get_connection() as connection:
        row = connection.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
        return dict(row) if row else None

def update_student_db(student_id, name, email, country, age, id_number):
    with get_connection() as connection:
        connection.execute(
            'UPDATE students SET name = ?, email = ?, country = ?, age = ?, id_number = ? WHERE id = ?',
            (name, email, country, age, id_number, student_id),
        )

def delete_student_db(student_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM students WHERE id = ?', (student_id,))

def add_teacher(name, email, department, office_number, years_experience):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO teachers (name, email, department, office_number, years_experience) VALUES (?, ?, ?, ?, ?)',
            (name, email, department, office_number, years_experience),
        )

def get_teachers():
    with get_connection() as connection:
        rows = connection.execute('SELECT * FROM teachers').fetchall()
        return [dict(row) for row in rows]

def get_teacher_by_id(teacher_id):
    with get_connection() as connection:
        row = connection.execute('SELECT * FROM teachers WHERE id = ?', (teacher_id,)).fetchone()
        return dict(row) if row else None

def update_teacher_db(teacher_id, name, email, department, office_number, years_experience):
    with get_connection() as connection:
        connection.execute(
            'UPDATE teachers SET name = ?, email = ?, department = ?, office_number = ?, years_experience = ? WHERE id = ?',
            (name, email, department, office_number, years_experience, teacher_id),
        )

def delete_teacher_db(teacher_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM teachers WHERE id = ?', (teacher_id,))

def add_course(code, title, credits, department, teacher_id):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO courses (code, title, credits, department, teacher_id) VALUES (?, ?, ?, ?, ?)',
            (code, title, credits, department, teacher_id),
        )

def get_courses():
    with get_connection() as connection:
        rows = connection.execute('SELECT * FROM courses').fetchall()
        return [dict(row) for row in rows]

def get_course_by_id(course_id):
    with get_connection() as connection:
        row = connection.execute('SELECT * FROM courses WHERE id = ?', (course_id,)).fetchone()
        return dict(row) if row else None

def update_course_db(course_id, code, title, credits, department, teacher_id):
    with get_connection() as connection:
        connection.execute(
            'UPDATE courses SET code = ?, title = ?, credits = ?, department = ?, teacher_id = ? WHERE id = ?',
            (code, title, credits, department, teacher_id, course_id),
        )

def delete_course_db(course_id):
    with get_connection() as connection:
        connection.execute('DELETE FROM courses WHERE id = ?', (course_id,))
