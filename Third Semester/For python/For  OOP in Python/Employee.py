# class Employee:
#     def __init__(self,name,age,salary,role,company):
#         self.name = name
#         self.age = age
#         self.salary = salary
#         self.role = role
#         self.company = company
#     def display(self):
#         print("Name of the Employee is ",self.name)
#         print("Age of the Employee is ",self.age)
#         print("Salary of the Employee is ",self.salary)
#         print("Role of the Employee is ",self.role)
#         print("The Employee is working in the company",self.company)


# name = input("Enter the name of the Employee  ")
# age = int(input("Enter the age of the Employee  "))
# salary = int(input("Enter the salary of the Employee  "))
# role = input("Enter the role of the Employee  ")
# company = input("Enter the company of the Employee  ")
# Emp = Employee(name,age,salary,role,company)
# Emp.display()



# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def display(self):
#         print("Name of the Student is ",self.name)
#         print("Age of the Student is ",self.age)


# Name = input("Enter the name of the Student  ")
# Age = int(input("Enter the age of the Student  "))
# Student = Student(Name,Age)
# Student.display()



# Without using the self.attribute.
 
# class Student:
#     def __init__(self,name,age):
#         print("Name of the Student is ",name)
#         print("Age of the Student is ",age)
# name = input("Enter the name of the Student  ")
# age = int(input("Enter the age of the Student  "))
# Student = Student(name,age)


class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def display(self):
        print("Name of the Student is ",self.name)
        print("Marks of the Student is ",self.marks)

Name1 = input("Enter the name of the Student  ")
Marks1 = int(input("Enter the marks of the Student  "))
Student1 = Student(Name1,Marks1)
Student1.display()
Name2 = input("Enter the name of the Student  ")
Marks2 = int(input("Enter the marks of the Student  "))
Student2 = Student(Name2,Marks2)
Student2.display()