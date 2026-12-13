# API JSONPlaceholder

Aplicación de consola en Python que consume la API pública JSONPlaceholder.

**Estudiante:** Angela Perozo
**Asignatura:** Programación Orientada a Objetos – Sección AP.N2.C2

## Recursos implementados
posts, comments, albums, photos, todos y users, cada uno con
GET (todos), GET por ID, POST, PUT y DELETE.

## Ejecución
    python -m pip install requests prettytable
    python main.py

## Estructura
- `auxiliares/`: URLs y opciones del menú principal.
- `negocio/`: solicitudes HTTP con `requests`.
- `presentación/`: menús e interacción con el usuario.
- `main.py`: punto de inicio de la aplicación.