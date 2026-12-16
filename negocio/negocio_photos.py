"""Operaciones para el recurso photos de JSONPlaceholder."""

from auxiliares.urls import photos_url
from negocio.negocio_recursos import (
    obtener_todos as _obtener_todos,
    obtener_por_id as _obtener_por_id,
    crear as _crear,
    actualizar as _actualizar,
    eliminar as _eliminar,
)


def get_photos():
    """Obtiene todos los fotos."""
    return _obtener_todos(photos_url, "fotos")


def get_photo_by_id(photo_id):
    """Obtiene un elemento por ID."""
    return _obtener_por_id(photos_url, "foto", photo_id)


def post_photos(datos):
    """Crea un elemento con los campos propios de photos."""
    return _crear(photos_url, "foto", datos)


def update_photo(photo_id, datos):
    """Actualiza un elemento existente."""
    return _actualizar(photos_url, "foto", photo_id, datos)


def delete_photo(photo_id):
    """Elimina un elemento por ID."""
    return _eliminar(photos_url, "foto", photo_id)
