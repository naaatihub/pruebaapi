"""Operaciones para el recurso comments de JSONPlaceholder."""

from auxiliares.urls import comments_url
from negocio.negocio_recursos import (
    obtener_todos as _obtener_todos,
    obtener_por_id as _obtener_por_id,
    crear as _crear,
    actualizar as _actualizar,
    eliminar as _eliminar,
)


def get_comments():
    """Obtiene todos los comentarios."""
    return _obtener_todos(comments_url, "comentarios")


def get_comment_by_id(comment_id):
    """Obtiene un elemento por ID."""
    return _obtener_por_id(comments_url, "comentario", comment_id)


def post_comments(datos):
    """Crea un elemento con los campos propios de comments."""
    return _crear(comments_url, "comentario", datos)


def update_comment(comment_id, datos):
    """Actualiza un elemento existente."""
    return _actualizar(comments_url, "comentario", comment_id, datos)


def delete_comment(comment_id):
    """Elimina un elemento por ID."""
    return _eliminar(comments_url, "comentario", comment_id)
