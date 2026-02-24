import requests


modifica_licuadora_precio = {'id': 2, 'precio': 25.00}


with requests.Session() as client:
    csrf_r = client.get("http://localhost:8000/api/csrf/")
    token = csrf_r.json().get("csrfToken")
    print(f"Token: {token}")

    headers = {
        'X-CSRFToken': token,
        'Referer': 'http://localhost:8000/' 
    }

    put_r = client.put('http://localhost:8000/api/productos/', headers=headers, json=modifica_licuadora_precio)

    print(put_r.status_code)
    print(put_r.json())
