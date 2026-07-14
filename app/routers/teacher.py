from fastapi import APIRouter
from schemas.teacher import Teacher
from repositories.teacher  import (

add_teacher,
get_teacher,
get_teachers,
update_teacher_in_db,
delete_teacher_from_db
)

router=APIRouter(prefix="/teachers", tags=["teachers"])


@router.get("/{id}")

def teacher_detail(id:int):
    teacher=get_teacher(id)
    return teacher

@router.get("")
def list_teachers():
    teachers=get_teachers()
    return teachers


@router.post("")
def register_teacher(teacher:Teacher):
    add_teacher(teacher.name, teacher.age, teacher.email, teacher.country, teacher.course)
    return {"message":"teacher registered", "teacher":teacher}


@router.put("/{teacher_id}")
def update_teacher(teacher_id: int, teacher: Teacher):
    update_teacher_in_db(teacher_id, teacher)
    return {
        "message": "Teacher updated",
        "id": teacher_id,
        "teacher": teacher
    }

@router.delete("/{teacher_id}")
def remove_teacher(teacher_id: int):
    delete_teacher_from_db(teacher_id)
    return {"message": "Teacher deleted", "id": teacher_id}