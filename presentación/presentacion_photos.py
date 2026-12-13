"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from prettytable import PrettyTable, HRuleStyle

from negocio import (
    get_photos,
    get_photo_by_id,
    post_photos,
    update_photo,
    delete_photo
)

def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')

def _solicitar_id_foto():
    """Solicita un ID de foto dentro del rango disponible."""
    while True:
        id_foto = _solicitar_entero('Ingrese ID de la foto [1-5000]: ')
        if 1 <= id_foto <= 5000:
            return id_foto
        print('El ID de la foto debe estar entre 1 y 5000.')

def _solicitar_id_album():
    """Solicita un ID de álbum dentro del rango disponible."""
    while True:
        id_album = _solicitar_entero('Ingrese ID del álbum [1-100]: ')
        if 1 <= id_album <= 100:
            return id_album
        print('El ID del álbum debe estar entre 1 y 100.')

def _solicitar_url(mensaje):
    """Solicita una URL y repite la entrada mientras no comience con http."""
    while True:
        url = input(mensaje).strip()
        if url.startswith('http://') or url.startswith('https://'):
            return url
        print('Ingrese una URL válida (debe comenzar con http:// o https://).')

def _crear_tabla_foto():
    """Crea una tabla con el formato usado para mostrar fotos."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL Miniatura']
    tabla.max_width = {
        'Id': 10,
        'Id Álbum': 10,
        'Título': 40,
        'URL': 40,
        'URL Miniatura': 40
    }
    return tabla

def obtener_photos():
    """Consulta las fotos en negocio y las muestra en una tabla."""
    tabla_photos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photos = get_photos(tabla_photos)

    if len(tabla_photos.rows) > 0:
        print(tabla_photos)

def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    id_foto = _solicitar_id_foto()
    photo = get_photo_by_id(id_foto)
    if photo is None:
        return

    tabla_photo = _crear_tabla_foto()
    tabla_photo.add_row([
        photo['id'],
        photo['albumId'],
        photo['title'],
        photo['url'],
        photo['thumbnailUrl']
    ])
    print(tabla_photo)

def crear_photo():
    """Solicita los datos requeridos y crea una foto."""
    id_album = _solicitar_id_album()
    titulo = input('Título de la foto: ')
    url = _solicitar_url('URL de la foto: ')
    url_miniatura = _solicitar_url('URL de la miniatura: ')
    post_photos(id_album, titulo, url, url_miniatura)

def actualizar_photo():
    """Solicita los datos de una foto y actualiza sus campos."""
    id_foto = _solicitar_id_foto()
    id_album = _solicitar_id_album()
    titulo = input('Nuevo título de la foto: ')
    url = _solicitar_url('Nueva URL de la foto: ')
    url_miniatura = _solicitar_url('Nueva URL de la miniatura: ')
    update_photo(id_foto, id_album, titulo, url, url_miniatura)

def eliminar_photo():
    """Solicita el ID de una foto y la elimina."""
    id_foto = _solicitar_id_foto()
    delete_photo(id_foto)