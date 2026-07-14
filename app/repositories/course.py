from database import get_connection
        
def add_course(name,code,trainer,venue,number_of_students):
    with get_connection() as connection:
        connection.execute(
            'INSERT INTO courses(name,code,trainer,venue,number_of_students) VALUES (?,?,?,?,?)',
            (name,code,trainer,venue,number_of_students),
        )
        
def get_courses():
    with get_connection() as connection:
        return connection.execute('SELECT * FROM courses').fetchall()
    
def get_course(course_id):
    with get_connection() as connection:
        return connection.execute('SELECT * FROM courses WHERE id=?', (course_id,)).fetchone()
    

def delete_record(table_name, id):
     allowed_tables = {"students", "courses", "teachers"}
     if table_name not in allowed_tables:
        raise ValueError(f"Unauthorized table access: {table_name}")
     with get_connection() as connection:
         connection.execute(f'DELETE FROM {table_name} WHERE id = ?', (id,))


def update_course_in_db(course_id, name, code, trainer, venue, number_of_students):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE courses
            SET name = ?, code = ?, trainer = ?, venue = ?, number_of_students = ?
            WHERE id = ?
            """,
            (name, code, trainer, venue, number_of_students, course_id)
        )