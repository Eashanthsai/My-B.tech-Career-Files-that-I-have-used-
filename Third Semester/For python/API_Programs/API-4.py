import requests
data = { "name":"Ravi", "course":"Python" }
response = requests.post("https://httpbin.org/post", json = data)
print("Status Code : " , response.status_code)
print("Response : " ,response.json()["json"])