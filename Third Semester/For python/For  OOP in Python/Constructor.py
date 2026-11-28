class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age


Name = input("Enter the name of the Student  ")
Age = int(input("Enter the age of the Student  "))
S1 = Student(Name,Age)
Name = input("Enter the name of the Student  ")
Age = int(input("Enter the age of the Student  "))
S2 = Student(Name,Age)
print(S1.name,S1.age)
print(S2.name,S2.age)