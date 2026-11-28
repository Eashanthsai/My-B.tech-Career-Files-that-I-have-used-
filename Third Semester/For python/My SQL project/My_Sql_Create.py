import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Eashanth@7775",
    database="College"
)
cursor = con.cursor()
sql = "INSERT INTO Student (id, Name, Age, Course) VALUES (%s, %s, %s, %s)"
values = (10, 'Rahul', 25, "CSE")
cursor.execute(sql, values)
con.commit()
print("Student inserted successfully")
con.close()
