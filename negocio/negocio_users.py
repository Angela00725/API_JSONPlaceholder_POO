"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url

CAMPOS_USUARIO = [
    'Id', 'Nombre', 'Usuario', 'Correo',
    'Dirección', 'Teléfono', 'Sitio web', 'Empresa'
]

ANCHOS_USUARIO = {
    'Id': 6,
    'Nombre': 20,
    'Usuario': 15,
    'Correo': 25,
    'Dirección': 40,
    'Teléfono': 20,
    'Sitio web': 18,
    'Empresa': 40
}

def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300

def _formatear_direccion(direccion):
    """Convierte el objeto address en un texto legible."""
    geo = direccion.get('geo', {})
    return (
        f"{direccion.get('street')}, {direccion.get('suite')}, "
        f"{direccion.get('city')} ({direccion.get('zipcode')}) "
        f"Geo: {geo.get('lat')}, {geo.get('lng')}"
    )

def _formatear_empresa(empresa):
    """Convierte el objeto company en un texto legible."""
    return (
        f"{empresa.get('name')} - {empresa.get('catchPhrase')} "
        f"({empresa.get('bs')})"
    )

def crear_fila_usuario(usuario):
    """Devuelve la fila de tabla correspondiente a un usuario."""
    return [
        usuario['id'],
        usuario['name'],
        usuario['username'],
        usuario['email'],
        _formatear_direccion(usuario['address']),
        usuario['phone'],
        usuario['website'],
        _formatear_empresa(usuario['company'])
    ]

def get_users(tabla: PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    respuesta = requests.get(users_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = CAMPOS_USUARIO
        tabla.max_width = ANCHOS_USUARIO
        for usuario in respuesta.json():
            tabla.add_row(crear_fila_usuario(usuario))
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print('No se pudieron obtener los usuarios.')

    return tabla

def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    respuesta = requests.get(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id}.')

    return None

def post_users(name, username, email, address, phone, website, company):
    """Crea un usuario. address y company son diccionarios anidados."""
    usuario = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }
    respuesta = requests.post(users_url, json=usuario)

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo crear el usuario.')

def update_user(user_id, name, username, email, address, phone, website, company):
    """Actualiza los datos de un usuario existente."""
    usuario = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }
    respuesta = requests.put(f'{users_url}/{user_id}', json=usuario)

    if _respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo actualizar el usuario.')

def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    respuesta = requests.delete(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print('No se pudo eliminar el usuario.')