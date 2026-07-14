from database import get_connection
        
def add_student(name,age,email,country, id_number):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO students(name,age,email,country, id_number) VALUES (?,?,?,?,?)',
            (name,age,email,country, id_number),

        )

def get_students():
    with get_connection() as connection:
        return connection.execute('SELECT * FROM students').fetchall()
    
def get_student(student_id):
    with get_connection() as connection:
        return connection.execute('SELECT * FROM students WHERE id=?', (student_id,)).fetchone()
    
def update_student_in_db(student_id, student):
    with get_connection() as connection:
        connection.execute(
            "UPDATE students SET name=?, age=?, email=?, country=?, course=? WHERE id=?",
            (student.name, student.age, student.email, student.country,student_id)
        )

def delete_student_from_db(student_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM students WHERE id=?",
            (student_id,)
        )