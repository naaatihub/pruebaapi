"""Operaciones para el recurso todos de JSONPlaceholder."""

from auxiliares.urls import todos_url
from negocio.negocio_recursos import (
    obtener_todos as _obtener_todos,
    obtener_por_id as _obtener_por_id,
    crear as _crear,
    actualizar as _actualizar,
    eliminar as _eliminar,
)


def get_todos():
    """Obtiene todos los tareas."""
    return _obtener_todos(todos_url, "tareas")


def get_todo_by_id(todo_id):
    """Obtiene un elemento por ID."""
    return _obtener_por_id(todos_url, "tarea", todo_id)


def post_todos(datos):
    """Crea un elemento con los campos propios de todos."""
    return _crear(todos_url, "tarea", datos)


def update_todo(todo_id, datos):
    """Actualiza un elemento existente."""
    return _actualizar(todos_url, "tarea", todo_id, datos)


def delete_todo(todo_id):
    """Elimina un elemento por ID."""
    return _eliminar(todos_url, "tarea", todo_id)
