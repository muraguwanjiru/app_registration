        
from database import get_connection

def add_teacher(name,age,email,country,course):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO teachers(name,age,email,country,course) VALUES (?,?,?,?,?)',
            (name,age,email,country,course),

        )
def get_teachers():
    with get_connection() as connection:
        return connection.execute('SELECT * FROM teachers').fetchall()
    
def get_teacher(couse_id):
    with get_connection() as connection:
        return connection.execute('SELECT * FROM teachers WHERE id=?', (couse_id,)).fetchone()
    
def update_teacher_in_db(teacher_id, teacher):
    with get_connection() as connection:
        connection.execute(
            "UPDATE teachers SET name=?, age=?, email=?, country=?, course=? WHERE id=?",
            (teacher.name, teacher.age, teacher.email, teacher.country, teacher.course, teacher_id)
        )

def delete_teacher_from_db(teacher_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM teachers WHERE id=?",
            (teacher_id,)
        )