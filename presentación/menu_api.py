"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import grupos
from presentación.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentación.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album
)

from presentación.presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo
)
def menu_posts():
    """Solicita y ejecuta una operación GET o CRUD para el grupo posts."""
    acciones = {
        "1": ("GET (todas)", obtener_posts),
        "2": ("GET por ID", obtener_post_por_id),
        "3": ("POST", crear_post),
        "4": ("PUT", actualizar_post),
        "5": ("DELETE", eliminar_post),
    }

    while True:
        print("\n=== Operaciones de posts ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")

def menu_albums():
    """Solicita y ejecuta una operación GET o CRUD para el grupo albums."""
    acciones = {
        "1": ("GET (todos)", obtener_albums),
        "2": ("GET por ID", obtener_album_por_id),
        "3": ("POST", crear_album),
        "4": ("PUT", actualizar_album),
        "5": ("DELETE", eliminar_album),
    }

    while True:
        print("\n=== Operaciones de albums ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")

def menu_todos():
    """Solicita y ejecuta una operación GET o CRUD para el grupo todos."""
    acciones = {
        "1": ("GET (todas)", obtener_todos),
        "2": ("GET por ID", obtener_todo_por_id),
        "3": ("POST", crear_todo),
        "4": ("PUT", actualizar_todo),
        "5": ("DELETE", eliminar_todo),
    }

    while True:
        print("\n=== Operaciones de todos ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print("6. Volver al menú principal")

        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")

def menu_principal():
    """Muestra el menú principal y abre el submenú del grupo elegido."""
    submenus = {
        "posts": menu_posts,
        "albums": menu_albums,
        "todos": menu_todos,
    }

    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print("0. Salir")

        seleccion = input("Seleccione el grupo de datos [0-6]: ").strip()
        if seleccion == "0":
            print("Hasta luego.")
            return
        if seleccion in grupos:
            grupo = grupos[seleccion]
            if grupo in submenus:
                submenus[grupo]()
            else:
                print(f"Las operaciones para '{grupo}' aún no están implementadas.")
        else:
            print("Opción no válida. Intente nuevamente.")