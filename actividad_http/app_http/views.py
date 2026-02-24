from django.http import JsonResponse
from django.shortcuts import render
from django.middleware.csrf import get_token
from .models import Producto
import json


# Create your views here.

def obtener_csrf_token(request):
    return JsonResponse({'csrfToken': get_token(request)})


def home(request):
    if request.method != 'GET':
        return JsonResponse({'message': 'Sólo se permite el método GET'}, status=405)
    return render(request, 'index.html', context={'productos': json.loads(api_productos(request).text)})


def api_productos(request):
    if request.method == 'GET':
        productos = Producto.objects.all()
        data = [{'id': p.id, 'nombre': p.nombre, 'precio': str(p.precio), 'descripcion': p.descripcion} for p in productos]
        return JsonResponse(data, safe=False)
    elif request.method == 'POST':
        # Datos aceptados en la petición:
        # json = [{'nombre': '', 'precio': '', 'descripcion': ''}, {}, {}, ...]
        data = json.loads(request.body)
        for item in data:
            Producto.objects.create(nombre=item['nombre'], precio=item['precio'], descripcion=item['descripcion'])
        return JsonResponse({'message': 'Productos creados'}, status=201)
    elif request.method == 'PUT':
        # json = {'id': <num>, 'nombre': '...'} || json = {'id': <num>, 'descripcion': '...'} || ...
        data = json.loads(request.body)
        producto = Producto.objects.get(id=data['id'])
        if 'nombre' in data:
            producto.nombre = data['nombre']
        if 'precio' in data:
            producto.precio = data['precio']
        if 'descripcion' in data:
            producto.descripcion = data['descripcion']
        producto.save()
        return JsonResponse({'message': 'Producto actualizado'}, status=200)
    elif request.method == 'DELETE':
        # json = [{'id': ...}, {'id': ...}, {'id': ...}, ...]
        data = json.loads(request.body)
        for item in data:
            Producto.objects.filter(id=item['id']).delete()
        return JsonResponse({'message': 'Productos eliminados'}, status=200)
