"""Operaciones para el recurso users de JSONPlaceholder."""

from auxiliares.urls import users_url
from negocio.negocio_recursos import (
    obtener_todos as _obtener_todos,
    obtener_por_id as _obtener_por_id,
    crear as _crear,
    actualizar as _actualizar,
    eliminar as _eliminar,
)


def get_users():
    """Obtiene todos los usuarios."""
    return _obtener_todos(users_url, "usuarios")


def get_user_by_id(user_id):
    """Obtiene un elemento por ID."""
    return _obtener_por_id(users_url, "usuario", user_id)


def post_users(datos):
    """Crea un elemento con los campos propios de users."""
    return _crear(users_url, "usuario", datos)


def update_user(user_id, datos):
    """Actualiza un elemento existente."""
    return _actualizar(users_url, "usuario", user_id, datos)


def delete_user(user_id):
    """Elimina un elemento por ID."""
    return _eliminar(users_url, "usuario", user_id)
