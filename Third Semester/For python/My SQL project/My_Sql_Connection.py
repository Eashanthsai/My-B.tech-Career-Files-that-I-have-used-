import mysql.connector
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Eashanth@7775",
    database="College"
)
cursor = con.cursor()
print("Connection established successfully")