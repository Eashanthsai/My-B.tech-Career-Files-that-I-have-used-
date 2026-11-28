class Marks:
    def __init__(self,marks):
        self.marks = marks
    def display(self):
        print("The marks of the Student : " , marks)

marks = int(input("Enter the marks of the Student  "))
M1 = Marks(marks)

M1.display()