from pydantic import BaseModel
class Course(BaseModel):
    name:str
    code:int
    trainer:str
    venue:str
    number_of_students:int