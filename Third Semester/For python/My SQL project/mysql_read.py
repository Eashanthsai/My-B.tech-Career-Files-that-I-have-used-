import mysql.connector
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Eashanth@7775",
    database="College"
)
cursor = con.cursor()
cursor.execute("SELECT * FROM Student")
data = cursor.fetchall()
for row in data:
    print(row)
con.close()