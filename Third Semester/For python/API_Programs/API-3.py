import requests
response = requests.get("https://jsonplaceholder.typicode.com/users/1")
data = response.json()
print("Name:" , data['name'])
print('Email:', data['email'])