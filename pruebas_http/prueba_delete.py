import requests


a_eliminar = [
    {'id': 1},
    {'id': 3},
]

with requests.Session() as client:
    csrf_r = client.get("http://localhost:8000/api/csrf/")
    token = csrf_r.json().get("csrfToken")
    print(f"Token: {token}")

    headers = {
        'X-CSRFToken': token,
        'Referer': 'http://localhost:8000/' 
    }

    delete_r = client.delete('http://localhost:8000/api/productos/', headers=headers, json=a_eliminar)

    print(delete_r.status_code)
    print(delete_r.json())
