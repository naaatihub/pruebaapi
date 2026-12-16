"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import grupos
from presentación.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentación.presentacion_comments import (
    obtener_comments, obtener_comment_por_id, crear_comment,
    actualizar_comment, eliminar_comment,
)
from presentación.presentacion_albums import (
    obtener_albums, obtener_album_por_id, crear_album,
    actualizar_album, eliminar_album,
)
from presentación.presentacion_photos import (
    obtener_photos, obtener_photo_por_id, crear_photo,
    actualizar_photo, eliminar_photo,
)
from presentación.presentacion_todos import (
    obtener_todos, obtener_todo_por_id, crear_todo,
    actualizar_todo, eliminar_todo,
)
from presentación.presentacion_users import (
    obtener_users, obtener_user_por_id, crear_user,
    actualizar_user, eliminar_user,
)

ACCIONES_RECURSOS = {
    "comments": (obtener_comments, obtener_comment_por_id, crear_comment, actualizar_comment, eliminar_comment),
    "albums": (obtener_albums, obtener_album_por_id, crear_album, actualizar_album, eliminar_album),
    "photos": (obtener_photos, obtener_photo_por_id, crear_photo, actualizar_photo, eliminar_photo),
    "todos": (obtener_todos, obtener_todo_por_id, crear_todo, actualizar_todo, eliminar_todo),
    "users": (obtener_users, obtener_user_por_id, crear_user, actualizar_user, eliminar_user),
}
RECURSOS = tuple(ACCIONES_RECURSOS)


def _menu_recurso(grupo):
    etiquetas = ("GET (todos)", "GET por ID", "POST", "PUT", "DELETE")
    acciones = dict(zip(("1", "2", "3", "4", "5"), zip(etiquetas, ACCIONES_RECURSOS[grupo])))
    while True:
        print(f"\n=== Operaciones de {grupo} ===")
        for opcion, (etiqueta, _) in acciones.items():
            print(f"{opcion}. {etiqueta}")
        print("6. Volver al menú principal")
        seleccion = input("Seleccione una operación [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print("Opción no válida. Intente nuevamente.")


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


def menu_principal():
    """Solicita y devuelve un grupo de datos de JSONPlaceholder."""
    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print("7. Salir")

        seleccion = input("Seleccione el grupo de datos [1-7]: ").strip()
        if seleccion == "7":
            print("Hasta luego.")
            return
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            if grupo == "posts":
                menu_posts()
            elif grupo in RECURSOS:
                _menu_recurso(grupo)
            continue

        print("Opción no válida. Intente nuevamente.")
