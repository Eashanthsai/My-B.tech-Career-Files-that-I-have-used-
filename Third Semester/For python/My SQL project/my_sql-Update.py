import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Eashanth@7775",
    database="College"
)
cursor = con.cursor()
sql = "UPDATE Student SET Name = %s, Age = %s, Course = %s WHERE id = %s"
values = ("Rahul", 26, "CSE", 10)
cursor.execute(sql, values)
con.commit()
print("Student updated successfully")
con.close()
