"""Presentación CRUD del recurso photos de JSONPlaceholder."""

from prettytable import PrettyTable, HRuleStyle
from urllib.parse import urlparse
from negocio.negocio_photos import (
    get_photos, get_photo_by_id, post_photos, update_photo, delete_photo
)

ID_MAXIMO = 5000
CAMPOS = ['albumId', 'title', 'url', 'thumbnailUrl']
ENCABEZADOS = ['ID', 'ID Álbum', 'Título', 'URL', 'Miniatura']
COLUMNAS = ['id', 'albumId', 'title', 'url', 'thumbnailUrl']


def _solicitar_texto(mensaje, campo=None):
    while True:
        valor = input(mensaje).strip()
        if not valor:
            print("Este campo no puede quedar vacío.")
        elif campo in ("url", "thumbnailUrl") and (urlparse(valor).scheme not in ("http", "https") or not urlparse(valor).netloc):
            print("Ingrese una URL válida que comience con http:// o https://.")
        else:
            return valor


def _solicitar_id():
    while True:
        try:
            identificador = int(input(f"Ingrese ID de fotos [1-{ID_MAXIMO}]: "))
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


def obtener_photos():
    """Consulta todos los fotos y muestra sus campos."""
    filas = get_photos()
    if filas is not None:
        if filas:
            _mostrar(filas)
        else:
            print("La API no devolvió fotos.")


def obtener_photo_por_id():
    """Solicita un ID y muestra un único resultado."""
    fila = get_photo_by_id(_solicitar_id())
    if fila:
        _mostrar([fila])


def crear_photo():
    """Solicita los campos de photo y lo crea."""
    post_photos(_solicitar_datos())


def actualizar_photo():
    """Solicita ID y campos, y actualiza el elemento."""
    identificador = _solicitar_id()
    update_photo(identificador, _solicitar_datos())


def eliminar_photo():
    """Solicita el ID y elimina el elemento."""
    delete_photo(_solicitar_id())
