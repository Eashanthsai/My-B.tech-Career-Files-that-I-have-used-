try:
    result = 20 + "10"
    print(result)
except TypeError:
    print("Error: Cannot add a number and a string.")