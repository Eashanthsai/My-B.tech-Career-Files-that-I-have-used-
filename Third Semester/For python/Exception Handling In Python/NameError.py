try:
    name = "python"
    age = 230
    print(age)
except NameError:
    print("Error: NameError occurred.")
finally:
    print("Execution completed.")