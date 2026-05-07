import pymysql

db_server=pymysql.connect(
    host="localhost",
    user="root",
    password="876706"
)

cursor=db_server.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS students")
cursor.execute("USE students")
cursor.execute("CREATE TABLE IF NOT EXISTS std_info(" \
"" \
"rollno INTEGER PRIMARY KEY AUTO_INCREMENT," \
"student_Name VARCHAR(100)," \
"student_Address VARCHAR(100)" \
")" \
"")

#sql="insert into std_info(rollno,student_Name,student_Address)values(%s,%s,%s)" 
#val=(2,"Om","pune")
#cursor.execute(sql,val)
db_server.commit()

db_server.close()
