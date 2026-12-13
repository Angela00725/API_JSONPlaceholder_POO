"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    CAMPOS_USUARIO,
    ANCHOS_USUARIO,
    crear_fila_usuario,
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user
)

def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')

def _solicitar_id_usuario():
    """Solicita un ID de usuario dentro del rango disponible."""
    while True:
        id_usuario = _solicitar_entero('Ingrese ID del usuario [1-10]: ')
        if 1 <= id_usuario <= 10:
            return id_usuario
        print('El ID del usuario debe estar entre 1 y 10.')

def _solicitar_texto(mensaje):
    """Solicita un texto y repite la entrada mientras esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('Este campo no puede quedar vacío.')

def _solicitar_correo():
    """Solicita un correo y repite la entrada mientras no tenga formato válido."""
    while True:
        correo = input('Correo electrónico: ').strip()
        if '@' in correo and '.' in correo.split('@')[-1]:
            return correo
        print('Ingrese un correo válido (ejemplo: nombre@dominio.cl).')

def _solicitar_direccion():
    """Solicita los datos de la dirección y devuelve el objeto anidado."""
    print('--- Dirección ---')
    return {
        'street': _solicitar_texto('Calle: '),
        'suite': _solicitar_texto('Departamento/Suite: '),
        'city': _solicitar_texto('Ciudad: '),
        'zipcode': _solicitar_texto('Código postal: '),
        'geo': {
            'lat': _solicitar_texto('Latitud: '),
            'lng': _solicitar_texto('Longitud: ')
        }
    }

def _solicitar_empresa():
    """Solicita los datos de la empresa y devuelve el objeto anidado."""
    print('--- Empresa ---')
    return {
        'name': _solicitar_texto('Nombre de la empresa: '),
        'catchPhrase': _solicitar_texto('Eslogan: '),
        'bs': _solicitar_texto('Rubro: ')
    }

def _solicitar_datos_usuario():
    """Solicita todos los campos de un usuario y los devuelve en una tupla."""
    nombre = _solicitar_texto('Nombre: ')
    username = _solicitar_texto('Nombre de usuario: ')
    correo = _solicitar_correo()
    direccion = _solicitar_direccion()
    telefono = _solicitar_texto('Teléfono: ')
    sitio_web = _solicitar_texto('Sitio web: ')
    empresa = _solicitar_empresa()
    return nombre, username, correo, direccion, telefono, sitio_web, empresa

def _crear_tabla_usuarios():
    """Crea una tabla con el formato usado para mostrar usuarios."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = CAMPOS_USUARIO
    tabla.max_width = ANCHOS_USUARIO
    return tabla

def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)

def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    id_usuario = _solicitar_id_usuario()
    usuario = get_user_by_id(id_usuario)
    if usuario is None:
        return

    tabla_user = _crear_tabla_usuarios()
    tabla_user.add_row(crear_fila_usuario(usuario))
    print(tabla_user)

def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    datos = _solicitar_datos_usuario()
    post_users(*datos)

def actualizar_user():
    """Solicita los datos de un usuario y actualiza sus campos."""
    id_usuario = _solicitar_id_usuario()
    datos = _solicitar_datos_usuario()
    update_user(id_usuario, *datos)

def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    id_usuario = _solicitar_id_usuario()
    delete_user(id_usuario)