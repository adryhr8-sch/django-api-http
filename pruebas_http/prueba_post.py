import requests


API_URL = "http://localhost:8000/api/productos/"

mis_productos: list[dict] = [
    {'nombre': 'Teclado', 'precio': 10.99, 'descripcion': 'RGB mecánico'},
    {'nombre': 'Licuadora', 'precio': 20.50, 'descripcion': 'Ninja Foodi'},
    {'nombre': 'Monitor', 'precio': 15.75, 'descripcion': '4K Nvidia'},
]

with requests.Session() as client:
    csrf_r = client.get("http://localhost:8000/api/csrf/")
    token = csrf_r.json().get("csrfToken")
    print(f"Token: {token}")

    print(csrf_r.cookies.get_dict())

    headers = {
        'X-CSRFToken': token,
        'Referer': 'http://localhost:8000/' 
    }
    
    post_r = client.post(API_URL, headers=headers, json=mis_productos)
    print(post_r.status_code)
    print(post_r.json())
