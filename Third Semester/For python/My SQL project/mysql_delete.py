import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Eashanth@7775",
    database="College"
)
cursor = con.cursor()
sql = "DELETE FROM Student WHERE id = %s"
values = (3,)
cursor.execute(sql, values)
con.commit()
print("Student deleted successfully")
con.close()