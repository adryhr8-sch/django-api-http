import requests


response = requests.get('http://localhost:8000/api/productos/')

print(response.status_code)
print(response.json())
