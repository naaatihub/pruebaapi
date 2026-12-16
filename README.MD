# Proyecto: API JSONPlaceholder

Este proyecto consume [JSONPlaceholder](https://jsonplaceholder.typicode.com), una API pública de prueba. Permite practicar solicitudes HTTP con distintos grupos de datos.

> **Estado del proyecto:** los flujos CRUD de los seis recursos están implementados.

---

## Ejecutar la aplicación

Se requiere Python y las dependencias `requests` y `prettytable`. Si no están instaladas en el intérprete seleccionado, instalar con:

```bash
python -m pip install requests prettytable
```

Iniciar la aplicación desde la carpeta del proyecto:

```bash
python main.py
```

El menú principal permite seleccionar uno de estos grupos:

1. `posts`
2. `comments`
3. `albums`
4. `photos`
5. `todos`
6. `users`

La opción `7` cierra la aplicación.

Cada grupo tiene un submenú con GET de todos, GET por ID, POST, PUT y DELETE.

<div style="page-break-after: always;"></div>

---

## Ejemplo implementado: `posts`

Al seleccionar `posts`, se muestran las operaciones:

| Opción | Método HTTP | Operación |
| --- | --- | --- |
| 1 | GET | Consulta y muestra todas las publicaciones. |
| 2 | GET | Solicita un ID entre 1 y 100 y muestra esa publicación. |
| 3 | POST | Solicita los datos y crea una publicación de prueba. |
| 4 | PUT | Solicita los datos y actualiza una publicación de prueba. El ID ingresado debe estar entre 1 y 100. |
| 5 | DELETE | Solicita el ID y elimina una publicación de prueba. |
| 6 | — | Sale del submenú. |

El código de referencia está organizado así:

| Archivo | Responsabilidad |
| --- | --- |
| `auxiliares/urls.py` | Define las URLs de los recursos de la API. |
| `auxiliares/menus.py` | Define las opciones numéricas del menú principal. |
| `presentación/menu_api.py` | Muestra el menú principal y conecta los submenús. |
| `presentación/presentacion_*.py` | Solicita los campos propios de cada recurso y presenta los resultados. |
| `negocio/negocio_*.py` | Define las operaciones HTTP para cada recurso. |
| `negocio/negocio_recursos.py` | Comparte el envío de solicitudes y la comprobación de respuestas 2xx. |
| `main.py` | Inicia la aplicación. |

### Datos de una publicación

El recurso `posts` usa estos campos:

```json
{
  "userId": 1,
  "title": "Título de la publicación",
  "body": "Contenido de la publicación"
}
```

Al crear una publicación, JSONPlaceholder devuelve además un `id` de ejemplo. Para obtener una publicación por ID, actualizarla o eliminarla se usa la ruta `/posts/{id}`.

### Respuestas HTTP

Una respuesta se considera exitosa si su código pertenece al rango 2xx:

```python
200 <= respuesta.status_code < 300
```

Por ejemplo, GET y PUT suelen responder `200`, mientras que POST suele responder `201`. JSONPlaceholder es una API de demostración: POST, PUT y DELETE devuelven respuestas de ejemplo, pero los cambios no quedan guardados permanentemente.

<div style="page-break-after: always;"></div>

---

## Recursos implementados

Cada grupo cuenta con GET para consultar todos los objetos, GET por ID, POST, PUT y DELETE. Se utilizan los campos propios de cada recurso.

| Grupo | URL | Campos principales |
| --- | --- | --- |
| `comments` | [`/comments`](https://jsonplaceholder.typicode.com/comments) | `postId`, `id`, `name`, `email`, `body` |
| `albums` | [`/albums`](https://jsonplaceholder.typicode.com/albums) | `userId`, `id`, `title` |
| `photos` | [`/photos`](https://jsonplaceholder.typicode.com/photos) | `albumId`, `id`, `title`, `url`, `thumbnailUrl` |
| `todos` | [`/todos`](https://jsonplaceholder.typicode.com/todos) | `userId`, `id`, `title`, `completed` |
| `users` | [`/users`](https://jsonplaceholder.typicode.com/users) | `id`, `name`, `username`, `email`, `address`, `phone`, `website`, `company` |

En `users`, los campos `address` y `company` contienen objetos anidados. En `todos`, `completed` es un valor booleano. Consideren estas diferencias al construir las solicitudes y al mostrar los resultados.

### Consideraciones de los datos

En `users`, las entradas `address` y `company` se solicitan como objetos con sus subcampos. En `todos`, `completed` se solicita como sí/no y se envía como booleano. Los IDs se validan antes de enviar solicitudes; los campos de texto vacíos, los correos y las URLs también se revisan donde corresponde. El `id` lo asigna la API y no se solicita al crear un objeto. Cualquier código HTTP 2xx se considera exitoso.

JSONPlaceholder simula POST, PUT y DELETE: sus respuestas no representan cambios permanentes en el servidor.

<div style="page-break-after: always;"></div>

---

## Lista de revisión

Si desea hacer un checklist para revisar que todo esté funcionando OK, puede usar este ejemplo.

- [ ] El grupo se puede seleccionar desde el menú principal.
- [ ] El submenú ofrece GET, POST, PUT y DELETE.
- [ ] GET muestra los campos propios del recurso.
- [ ] GET por ID solicita un ID y muestra solo el objeto correspondiente.
- [ ] POST envía un cuerpo JSON con los campos requeridos.
- [ ] PUT y DELETE usan el ID del recurso en la URL.
- [ ] Los IDs y demás entradas se validan antes de enviar la solicitud.
- [ ] Se acepta cualquier respuesta HTTP 2xx como exitosa.
- [ ] Los errores de la API se informan claramente.
- [ ] Se considera que las modificaciones de JSONPlaceholder son simuladas y no persistentes.

---
