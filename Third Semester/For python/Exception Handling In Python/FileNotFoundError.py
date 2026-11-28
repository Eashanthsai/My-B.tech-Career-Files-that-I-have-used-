try:
    file = open("Student.txt", "r")
except:
    print("Error: FileNotFoundError occurred. The file 'Student.txt' does not exist.")
else:
    print("File opened successfully.")
finally:
    print("Execution completed.")