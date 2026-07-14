from database import get_connection
def create_table():
   with get_connection() as connection:
        connection.execute('''CREATE TABLE IF NOT EXISTS courses(
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           name TEXT NOT NULL,
                           code INTEGER NOT NULL,
                           trainer TEXT NOT NULL,
                           venue TEXT NOT NULL,
                           number_of_students INTEGER NOT NULL)''')