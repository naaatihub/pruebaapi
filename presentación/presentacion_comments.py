"""Presentación CRUD del recurso comments de JSONPlaceholder."""

from prettytable import PrettyTable, HRuleStyle
from negocio.negocio_comments import (
    get_comments, get_comment_by_id, post_comments, update_comment, delete_comment
)

ID_MAXIMO = 500
CAMPOS = ['postId', 'name', 'email', 'body']
ENCABEZADOS = ['ID', 'ID Post', 'Nombre', 'Correo', 'Contenido']
COLUMNAS = ['id', 'postId', 'name', 'email', 'body']


def _solicitar_texto(mensaje, campo=None):
    while True:
        valor = input(mensaje).strip()
        if not valor:
            print("Este campo no puede quedar vacío.")
        elif campo == "email" and ("@" not in valor or "." not in valor.rsplit("@", 1)[-1]):
            print("Ingrese un correo electrónico válido.")
        else:
            return valor


def _solicitar_id():
    while True:
        try:
            identificador = int(input(f"Ingrese ID de comentarios [1-{ID_MAXIMO}]: "))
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


def obtener_comments():
    """Consulta todos los comentarios y muestra sus campos."""
    filas = get_comments()
    if filas is not None:
        if filas:
            _mostrar(filas)
        else:
            print("La API no devolvió comentarios.")


def obtener_comment_por_id():
    """Solicita un ID y muestra un único resultado."""
    fila = get_comment_by_id(_solicitar_id())
    if fila:
        _mostrar([fila])


def crear_comment():
    """Solicita los campos de comment y lo crea."""
    post_comments(_solicitar_datos())


def actualizar_comment():
    """Solicita ID y campos, y actualiza el elemento."""
    identificador = _solicitar_id()
    update_comment(identificador, _solicitar_datos())


def eliminar_comment():
    """Solicita el ID y elimina el elemento."""
    delete_comment(_solicitar_id())
