from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import database

app = FastAPI()

# Auto-generate all tables on server spin-up
database.create_tables()

# --- PYDANTIC SCHEMAS ---
class Student(BaseModel):
    name: str
    country: str
    id_number: int
    email: str
    age: int

class Teacher(BaseModel):
    name: str
    email: str
    department: str
    office_number: str
    years_experience: int

class Course(BaseModel):
    code: str
    title: str
    credits: int
    department: str
    teacher_id: Optional[int] = None

# --- HOME ENDPOINT ---
@app.get("/")
def home():
    return {"Message": "Welcome to my api server"}

# --- STUDENT ENDPOINTS (EXTENDED WITH FULL CRUD) ---
@app.post("/students")
def register_student(student: Student):
    database.add_student(student.name, student.email, student.country, student.age, student.id_number)
    return {"Message": "Student registered successfully"}

@app.get("/students")
def list_students(): 
    return database.get_students()

@app.get("/students/{student_id}")
def view_student(student_id: int):
    student = database.get_student_by_id(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    existing = database.get_student_by_id(student_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Student not found")
    database.update_student_db(student_id, student.name, student.email, student.country, student.age, student.id_number)
    return {"Message": "Student updated successfully"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    existing = database.get_student_by_id(student_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Student not found")
    database.delete_student_db(student_id)
    return {"Message": "Student deleted successfully"}

# --- TEACHER ENDPOINTS ---
@app.post("/teachers")
def register_teacher(teacher: Teacher):
    database.add_teacher(teacher.name, teacher.email, teacher.department, teacher.office_number, teacher.years_experience)
    return {"Message": "Teacher registered successfully"}

@app.get("/teachers")
def list_teachers():
    return database.get_teachers()

@app.get("/teachers/{teacher_id}")
def view_teacher(teacher_id: int):
    teacher = database.get_teacher_by_id(teacher_id)
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return teacher

@app.put("/teachers/{teacher_id}")
def update_teacher(teacher_id: int, teacher: Teacher):
    existing = database.get_teacher_by_id(teacher_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Teacher not found")
    database.update_teacher_db(teacher_id, teacher.name, teacher.email, teacher.department, teacher.office_number, teacher.years_experience)
    return {"Message": "Teacher updated successfully"}

@app.delete("/teachers/{teacher_id}")
def delete_teacher(teacher_id: int):
    existing = database.get_teacher_by_id(teacher_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Teacher not found")
    database.delete_teacher_db(teacher_id)
    return {"Message": "Teacher deleted successfully"}

# --- COURSE ENDPOINTS ---
@app.post("/courses")
def register_course(course: Course):
    database.add_course(course.code, course.title, course.credits, course.department, course.teacher_id)
    return {"Message": "Course registered successfully"}

@app.get("/courses")
def list_courses():
    return database.get_courses()

@app.get("/courses/{course_id}")
def view_course(course_id: int):
    course = database.get_course_by_id(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@app.put("/courses/{course_id}")
def update_course(course_id: int, course: Course):
    existing = database.get_course_by_id(course_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Course not found")
    database.update_course_db(course_id, course.code, course.title, course.credits, course.department, course.teacher_id)
    return {"Message": "Course updated successfully"}

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    existing = database.get_course_by_id(course_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Course not found")
    database.delete_course_db(course_id)
    return {"Message": "Course deleted successfully"}
