# class Student:
#     def __init__(self,name,age,course):
#         self.name = name
#         self.sge = age
#         self.course = course
#     def __str__(self):
#         return "Name:" + self.name + " Age:" + str(self.sge) + " Course:" + self.course


# name = input("Enter the name of the student:")
# age = int(input("Enter the age of the student:"))
# course = input("Enter the course of the student:")
# s = Student(name,age,course)
# print(s)    
class Student:
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course

name = input("Enter the name of the student:")
age = int(input("Enter the age of the student:"))
course = input("Enter the course of the student:")
s = Student(name,age,course)
print(s)