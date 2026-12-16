"""Operaciones para el recurso albums de JSONPlaceholder."""

from auxiliares.urls import albums_url
from negocio.negocio_recursos import (
    obtener_todos as _obtener_todos,
    obtener_por_id as _obtener_por_id,
    crear as _crear,
    actualizar as _actualizar,
    eliminar as _eliminar,
)


def get_albums():
    """Obtiene todos los álbumes."""
    return _obtener_todos(albums_url, "álbumes")


def get_album_by_id(album_id):
    """Obtiene un elemento por ID."""
    return _obtener_por_id(albums_url, "álbum", album_id)


def post_albums(datos):
    """Crea un elemento con los campos propios de albums."""
    return _crear(albums_url, "álbum", datos)


def update_album(album_id, datos):
    """Actualiza un elemento existente."""
    return _actualizar(albums_url, "álbum", album_id, datos)


def delete_album(album_id):
    """Elimina un elemento por ID."""
    return _eliminar(albums_url, "álbum", album_id)
