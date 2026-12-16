"""Operaciones de negocio para comunicarse con JSONPlaceholder."""

from negocio.negocio_posts import (
    get_posts,
    get_post_by_id,
    post_posts,
    update_post,
    delete_post
)

from negocio.negocio_recursos import (
    obtener_todos, obtener_por_id, crear, actualizar, eliminar
)

from negocio import negocio_comments, negocio_albums, negocio_photos, negocio_todos, negocio_users
