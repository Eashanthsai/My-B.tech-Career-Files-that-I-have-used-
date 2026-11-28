student ={
    "name" : "Eashanth",
    "Age" : 20,
    "Marks" : 100
}
try:
    print(student["Marks"])
except KeyError:
    print("Error: Key 'Marks' not found in the student dictionary.")