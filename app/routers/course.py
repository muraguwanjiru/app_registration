from fastapi import APIRouter
from schemas.course import Course
from repositories.course import (

add_course,
get_course,
get_courses,
delete_record,
update_course_in_db
)

router=APIRouter(prefix="/courses", tags=["courses"])

@router.get("")

def course_details(id:int):
    course=get_course(id)
    return course

@router.get("/{course_id}")

def list_courses():
    courses=get_courses()
    return courses

@router.post("/{course_id}")
def register_course(course:Course):
    add_course(course.name, course.code, course.trainer, course.venue, course.number_of_students)
    return {"message":"course registered", "course":course}

@router.put("/{course_id}")
def update_course(course_id: int, course: Course):
    update_course_in_db(
        course_id, 
        course.name, 
        course.code, 
        course.trainer, 
        course.venue, 
        course.number_of_students
    )
    return {"message": "course updated", "id": course_id, "course": course}

@router.delete("/{course_id}")
def remove_course(id: int):
    delete_record("courses",id)
    return {"message": "Course deleted"}