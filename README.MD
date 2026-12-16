# Consumo de API REST con Python: JSONPlaceholder
Natalia Sandoval IEIN2C2
Aplicación de consola en Python que consume [JSONPlaceholder](https://jsonplaceholder.typicode.com), una API pública pensada para pruebas. Permite consultar, crear, modificar y eliminar datos de seis recursos distintos mediante solicitudes HTTP.

> **Importante:** JSONPlaceholder es una API de demostración. Las operaciones POST, PUT y DELETE devuelven una respuesta simulada, pero los cambios **no se guardan** en el servidor.

---

## Requisitos e instalación

- Python 3.8 o superior
- Librerías `requests` y `prettytable`

Instalar las dependencias:

```bash
python -m pip install requests prettytable
```

Ejecutar el programa desde la carpeta raíz del proyecto:

```bash
python main.py
```

---

## Menú principal

Al iniciar, la aplicación muestra un menú con los recursos disponibles:

1. `posts`
2. `comments`
3. `albums`
4. `photos`
5. `todos`
6. `users`
7. Salir

Cada recurso abre su propio submenú con las mismas operaciones básicas (CRUD).

---

## Operaciones disponibles

| Opción | Método HTTP | Descripción |
| --- | --- | --- |
| 1 | GET | Lista todos los registros del recurso. |
| 2 | GET | Pide un ID y muestra únicamente ese registro. |
| 3 | POST | Pide los datos y crea un registro nuevo. |
| 4 | PUT | Pide un ID y los datos nuevos para actualizar un registro. |
| 5 | DELETE | Pide un ID y elimina el registro. |
| 6 | — | Vuelve al menú principal. |

---

## Estructura del proyecto

El código está dividido en capas para separar la interacción con el usuario de la lógica que se comunica con la API.

```text
proyecto/
├── main.py
├── auxiliares/
│   ├── urls.py
│   └── menus.py
├── negocio/
│   ├── __init__.py
│   └── negocio_<recurso>.py
└── presentación/
    ├── __init__.py
    ├── menu_api.py
    └── presentacion_<recurso>.py
```

| Archivo o carpeta | Responsabilidad |
| --- | --- |
| `main.py` | Punto de entrada de la aplicación. |
| `auxiliares/urls.py` | Guarda las URLs base de cada recurso. |
| `auxiliares/menus.py` | Define las opciones numéricas de los menús. |
| `negocio/` | Envía las solicitudes HTTP con `requests` y procesa las respuestas. |
| `presentación/` | Pide datos por consola, valida entradas y muestra resultados en tablas. |
| `presentación/menu_api.py` | Controla el menú principal y los submenús de cada recurso. |

---

## Recursos y campos

| Recurso | Endpoint | Campos |
| --- | --- | --- |
| `posts` | `/posts` | `userId`, `id`, `title`, `body` |
| `comments` | `/comments` | `postId`, `id`, `name`, `email`, `body` |
| `albums` | `/albums` | `userId`, `id`, `title` |
| `photos` | `/photos` | `albumId`, `id`, `title`, `url`, `thumbnailUrl` |
| `todos` | `/todos` | `userId`, `id`, `title`, `completed` |
| `users` | `/users` | `id`, `name`, `username`, `email`, `address`, `phone`, `website`, `company` |

Consideraciones por recurso:

- En `todos`, el campo `completed` es booleano (`true` / `false`).
- En `users`, `address` y `company` son objetos anidados, por lo que se muestran y se envían de forma distinta al resto de los campos.
- Para consultar, actualizar o eliminar un registro se usa la ruta `/<recurso>/{id}`.

Ejemplo de cuerpo JSON para crear un `todo`:

```json
{
  "userId": 1,
  "title": "Estudiar para la evaluación",
  "completed": false
}
```

---

## Manejo de respuestas HTTP

Una solicitud se considera exitosa cuando el código de estado está en el rango 2xx:

```python
200 <= respuesta.status_code < 300
```

Códigos habituales:

| Código | Significado | Operación típica |
| --- | --- | --- |
| 200 | OK | GET, PUT, DELETE |
| 201 | Created | POST |
| 404 | Not Found | ID inexistente |

Si la API responde con un error o la conexión falla, el programa muestra un mensaje claro en lugar de cerrarse.

---

## Validaciones

- Los IDs deben ser números enteros dentro del rango permitido por el recurso.
- Los campos de texto no pueden quedar vacíos.
- El campo `completed` solo acepta valores válidos (sí / no).
- Las opciones de los menús se validan antes de ejecutar cualquier acción.

---

## Lista de verificación

- [ ] Todos los recursos se pueden elegir desde el menú principal.
- [ ] Cada submenú ofrece GET, GET por ID, POST, PUT y DELETE.
- [ ] GET muestra los campos propios de cada recurso.
- [ ] GET por ID muestra solo el registro solicitado.
- [ ] POST envía un JSON con los campos requeridos.
- [ ] PUT y DELETE incluyen el ID en la URL.
- [ ] Las entradas inválidas se rechazan antes de enviar la solicitud.
- [ ] Cualquier código 2xx se interpreta como éxito.
- [ ] Los errores de la API y de conexión se informan correctamente.
- [ ] Se tiene presente que los cambios en JSONPlaceholder son simulados.
