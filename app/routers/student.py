from fastapi import APIRouter, HTTPException 
from schemas.student import Student
from repositories.student import (
    add_student,
    get_students,       
    get_student_by_id,
    update_student_db,
    delete_student_db,
)


router = APIRouter(prefix="/students", tags=["students"])


@router.post("") 
def register_student(student: Student):
    
    add_student(
        student.name,
        student.age,
        student.email,
        student.country,
        student.id_number,
    )
    return {"Message": "Student registered successfully"}


@router.get("")  
def list_students():
    return get_students() 


@router.get("/{student_id}") 
def view_student(student_id: int):
    student = get_student_by_id(student_id) 
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@router.put("/{student_id}") 
def update_student(student_id: int, student: Student):
    existing = get_student_by_id(student_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Student not found")

    update_student_db(
        student_id,
        student.name,
        student.age,
        student.email,
        student.country,
        student.id_number,
    )
    return {"Message": "Student updated successfully"}


@router.delete("/{student_id}") 
def delete_student(student_id: int):
    existing = get_student_by_id(student_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Student not found")

    delete_student_db(student_id)
    return {"Message": "Student deleted successfully"}
