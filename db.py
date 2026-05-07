from sqlalchemy import create_engine ,Column,Integer ,String,Float
from sqlalchemy.orm import declarative_base,sessionmaker,session

url="mysql+pymysql://root:876706@localhost/students"

engine=create_engine(url)

SessionLocal=sessionmaker(bind=engine)

Base=declarative_base()

class student(Base):

    __tablename__="std_info"

    rollno=Column(Integer ,primary_key=True)
    student_Name=Column(String(100))
    student_Address=Column(String(200))

Base.metadata.create_all(engine)


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
        


