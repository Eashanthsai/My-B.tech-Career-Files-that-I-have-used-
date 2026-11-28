# class AgeError(Exception):
#     pass
# try:
#     age = int(input("Enter your age: "))
#     if age < 18:
#         raise AgeError("Age must be at least 18.")
#     print(f"Your age is {age}. YOU ARE ELIGIBLE")

# except AgeError as e:
#     print(f"Error: {e}")

# class MarksError(Exception):
#     pass
# try:
#     marks = int(input("Enter your marks: "))
#     if marks < 0 or marks > 100:
#         raise MarksError("Marks must be between 0 and 100.")
#     print(f"Your marks are {marks}.")
# except MarksError as e:
#     print(f"Error: {e}")

# class EvennumberError(Exception):
#     pass
# try:
#     number = int(input("Enter the number:" ))
#     if number % 2 != 0:
#         raise EvennumberError("The number must be even.")
# except EvennumberError as e:
#     print(f"Error: {e}")

# class positiveNumberError(Exception):
#     pass
# try:
#     number = int(input("Enter the number: "))
#     if number < 0:
#         raise positiveNumberError("The number must be positive.")
# except positiveNumberError as e:
#     print(f"Error: {e}")


# class PasswordValidationerror(Exception):
#     pass
# try:
#     password = input("Enter your password: ")
#     if password == "1234" or password == "abcd":
#         raise PasswordValidationerror("Password is not valid.")
#     print(f"Your password is {password}.")
# except PasswordValidationerror as e:
#     print(f"Error: {e}")
