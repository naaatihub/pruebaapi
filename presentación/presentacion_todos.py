"""Presentación CRUD del recurso todos de JSONPlaceholder."""

from prettytable import PrettyTable, HRuleStyle
from negocio.negocio_todos import (
    get_todos, get_todo_by_id, post_todos, update_todo, delete_todo
)

ID_MAXIMO = 200
CAMPOS = ['userId', 'title', 'completed']
ENCABEZADOS = ['ID', 'ID Usuario', 'Título', 'Completada']
COLUMNAS = ['id', 'userId', 'title', 'completed']


def _solicitar_texto(mensaje, campo=None):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este campo no puede quedar vacío.")


def _solicitar_id():
    while True:
        try:
            identificador = int(input(f"Ingrese ID de tareas [1-{ID_MAXIMO}]: "))
            if 1 <= identificador <= ID_MAXIMO:
                return identificador
        except ValueError:
            pass
        print(f"Ingrese un ID entero entre 1 y {ID_MAXIMO}.")


def _solicitar_datos():
    datos = {}
    for campo in CAMPOS:
        if campo in ("userId", "postId", "albumId"):
            topes = {"userId": 10, "postId": 100, "albumId": 100}
            relaciones = {"userId": "usuario", "postId": "post", "albumId": "álbum"}
            while True:
                try:
                    valor = int(input(f"ID de {relaciones[campo]} [1-{topes[campo]}]: "))
                    if 1 <= valor <= topes[campo]:
                        datos[campo] = valor
                        break
                except ValueError:
                    pass
                print(f"Ingrese un ID entero entre 1 y {topes[campo]}.")
        elif campo == "completed":
            while True:
                valor = input("¿Completada? [s/n]: ").strip().lower()
                if valor in ("s", "si", "sí", "true", "1"):
                    datos[campo] = True
                    break
                if valor in ("n", "no", "false", "0"):
                    datos[campo] = False
                    break
                print("Ingrese s o n.")
        elif campo in ("address", "company"):
            subcampos = ("street", "suite", "city", "zipcode") if campo == "address" else ("name", "catchPhrase", "bs")
            objeto = {subcampo: input(f"{campo}.{subcampo}: ").strip() for subcampo in subcampos}
            if campo == "address":
                objeto["geo"] = {coordenada: input(f"address.geo.{coordenada}: ").strip() for coordenada in ("lat", "lng")}
            datos[campo] = objeto
        else:
            datos[campo] = _solicitar_texto(f"{campo}: ", campo)
    return datos


def _mostrar(filas):
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ENCABEZADOS
    tabla.max_width = 35
    for fila in filas:
        tabla.add_row([fila.get(campo, "") for campo in COLUMNAS])
    print(tabla)


def obtener_todos():
    """Consulta todos los tareas y muestra sus campos."""
    filas = get_todos()
    if filas is not None:
        if filas:
            _mostrar(filas)
        else:
            print("La API no devolvió tareas.")


def obtener_todo_por_id():
    """Solicita un ID y muestra un único resultado."""
    fila = get_todo_by_id(_solicitar_id())
    if fila:
        _mostrar([fila])


def crear_todo():
    """Solicita los campos de todo y lo crea."""
    post_todos(_solicitar_datos())


def actualizar_todo():
    """Solicita ID y campos, y actualiza el elemento."""
    identificador = _solicitar_id()
    update_todo(identificador, _solicitar_datos())


def eliminar_todo():
    """Solicita el ID y elimina el elemento."""
    delete_todo(_solicitar_id())
