"""Operaciones HTTP compartidas por los recursos JSONPlaceholder."""

import requests

PARTICIPIOS = {
    "comentario": ("creado", "actualizado", "eliminado"),
    "álbum": ("creado", "actualizado", "eliminado"),
    "foto": ("creada", "actualizada", "eliminada"),
    "tarea": ("creada", "actualizada", "eliminada"),
    "usuario": ("creado", "actualizado", "eliminado"),
}


def _exito(respuesta):
    return 200 <= respuesta.status_code < 300


def obtener_todos(url, nombre):
    try:
        respuesta = requests.get(url, timeout=15)
        if _exito(respuesta):
            return respuesta.json() if respuesta.content else []
        print(f"No se pudieron obtener {nombre} (HTTP {respuesta.status_code}).")
    except (requests.RequestException, ValueError) as error:
        print(f"Error al obtener {nombre}: {error}")
    return None


def obtener_por_id(url, recurso, identificador):
    try:
        respuesta = requests.get(f"{url}/{identificador}", timeout=15)
        if _exito(respuesta):
            dato = respuesta.json() if respuesta.content else None
            if dato:
                return dato
            print(f"No existe {recurso} con ID {identificador}.")
        else:
            print(f"No se pudo obtener {recurso} {identificador} (HTTP {respuesta.status_code}).")
    except (requests.RequestException, ValueError) as error:
        print(f"Error al obtener {recurso}: {error}")
    return None


def crear(url, recurso, datos):
    return _enviar("POST", url, recurso, datos)


def actualizar(url, recurso, identificador, datos):
    return _enviar("PUT", f"{url}/{identificador}", recurso, datos)


def _enviar(metodo, url, recurso, datos):
    accion = 0 if metodo == "POST" else 1
    verbo = "crear" if metodo == "POST" else "actualizar"
    try:
        respuesta = requests.request(metodo, url, json=datos, timeout=15)
        if _exito(respuesta):
            print(f"{recurso.capitalize()} {PARTICIPIOS[recurso][accion]} con éxito.")
            if respuesta.content:
                print("Respuesta:", respuesta.json())
            return respuesta.json() if respuesta.content else {}
        print(f"No se pudo {verbo} {recurso} (HTTP {respuesta.status_code}).")
    except (requests.RequestException, ValueError) as error:
        print(f"Error al {verbo} {recurso}: {error}")
    return None


def eliminar(url, recurso, identificador):
    try:
        respuesta = requests.delete(f"{url}/{identificador}", timeout=15)
        if _exito(respuesta):
            eliminado = PARTICIPIOS[recurso][2]
            print(f"{recurso.capitalize()} {identificador} {eliminado} con éxito.")
            return True
        print(f"No se pudo eliminar {recurso} {identificador} (HTTP {respuesta.status_code}).")
    except requests.RequestException as error:
        print(f"Error al eliminar {recurso}: {error}")
    return False
