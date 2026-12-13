"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
    delete_comment
)

def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')

def _solicitar_id_comentario():
    """Solicita un ID de comentario dentro del rango disponible."""
    while True:
        id_comentario = _solicitar_entero('Ingrese ID del comentario [1-500]: ')
        if 1 <= id_comentario <= 500:
            return id_comentario
        print('El ID del comentario debe estar entre 1 y 500.')

def _solicitar_id_post():
    """Solicita un ID de publicación dentro del rango disponible."""
    while True:
        id_post = _solicitar_entero('Ingrese ID de la publicación [1-100]: ')
        if 1 <= id_post <= 100:
            return id_post
        print('El ID de la publicación debe estar entre 1 y 100.')

def _solicitar_correo():
    """Solicita un correo y repite la entrada mientras no tenga formato válido."""
    while True:
        correo = input('Correo electrónico: ').strip()
        if '@' in correo and '.' in correo.split('@')[-1]:
            return correo
        print('Ingrese un correo válido (ejemplo: nombre@dominio.cl).')

def obtener_comments():
    """Consulta los comentarios en negocio y los muestra en una tabla."""
    tabla_comments = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comments = get_comments(tabla_comments)

    if len(tabla_comments.rows) > 0:
        print(tabla_comments)

def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    id_comentario = _solicitar_id_comentario()
    comment = get_comment_by_id(id_comentario)
    if comment is None:
        return

    tabla_comment = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comment.field_names = ['Id', 'Id Publicación', 'Nombre', 'Correo', 'Comentario']
    tabla_comment.max_width = {
        'Id': 10,
        'Id Publicación': 15,
        'Nombre': 30,
        'Correo': 30,
        'Comentario': 80
    }
    tabla_comment.add_row([
        comment['id'],
        comment['postId'],
        comment['name'],
        comment['email'],
        comment['body']
    ])
    print(tabla_comment)

def crear_comment():
    """Solicita los datos requeridos y crea un comentario."""
    id_post = _solicitar_id_post()
    nombre = input('Nombre: ')
    correo = _solicitar_correo()
    contenido = input('Comentario: ')
    post_comments(id_post, nombre, correo, contenido)

def actualizar_comment():
    """Solicita los datos de un comentario y actualiza sus campos."""
    id_comentario = _solicitar_id_comentario()
    id_post = _solicitar_id_post()
    nombre = input('Nuevo nombre: ')
    correo = _solicitar_correo()
    contenido = input('Nuevo comentario: ')
    update_comment(id_comentario, id_post, nombre, correo, contenido)

def eliminar_comment():
    """Solicita el ID de un comentario y lo elimina."""
    id_comentario = _solicitar_id_comentario()
    delete_comment(id_comentario)