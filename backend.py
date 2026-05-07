from fastapi import FastAPI ,Depends
from sqlalchemy.orm import Session
from create_db import *
from db import *



app = FastAPI()


@app.get("/students")
def get_students(db:Session=Depends(get_db)):

    students=db.query(student).all()
    return students

@app.post("/students")
def create_student(newstudent:str,newroll_no:int,newstudent_Address:str,db:Session=Depends(get_db)):

    student1=student(rollno=newroll_no,student_Name=newstudent,student_Address=newstudent_Address)
    
    db.add(student1)
    db.commit()
    return (f"Student {newstudent} successfully added")
@app.put("/students/{rollno}")
def update_student(rollno:int,newAddress:str, db:Session=Depends(get_db)):
    student1=db.query(student).filter(student.rollno==rollno).first()
    
    if student1:
        student1.student_Address=newAddress
        db.commit()

        return (f"Student Address successfully changed")
    return (f"student with {rollno} not found")

@app.delete("/students/{rollno}")
def delete_sudent(rollno:int,db:Session=Depends(get_db)):
    student1=db.query(student).filter(student.rollno==rollno).first()
    
    if student1:
        db.delete(student1)
        db.commit()
        return (f"Student successfully deleted")
    return(f"student Not found")

