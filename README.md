# Tienda API Flask

API REST para gestionar categorías, marcas y productos de una tienda y subir imágenes de productos a Cloudinary.

Proyecto final del módulo 02 de Backend TECSUP. Basado en la [plantilla del docente](https://github.com/arnoldbgm/Flask-boilerplate).

## Tecnologías utilizadas

Python 3.12+, Flask, Flask-RESTful, SQLAlchemy, Flask-Migrate, Pydantic, PostgreSQL (Neon) y Cloudinary.

## Instalación

Desde la carpeta del proyecto, ejecuta en PowerShell los siguientes comandos.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

## Configuración de Neon y Cloudinary

Completa estas variables en `.env` y mantén tus credenciales en privado.

- `DATABASE_URL` debe contener la cadena de conexión directa a PostgreSQL de Neon con SSL y puerto `5432`.
- `CLOUDINARY_URL` debe contener la URL de configuración de tu cuenta de Cloudinary.

## Migraciones

```powershell
.\.venv\Scripts\flask.exe db upgrade
```

## Iniciar Flask

```powershell
.\.venv\Scripts\python.exe app.py
```

## Endpoints

La URL base es `http://127.0.0.1:5000/api`.

| Método | Ruta | Acción |
|---|---|---|
| GET | /categorias | Listar categorías |
| POST | /categorias | Crear categoría |
| GET | /marcas | Listar marcas |
| POST | /marcas | Crear marca |
| GET | /productos | Listar productos |
| GET | /productos/{id} | Consultar un producto |
| POST | /productos | Registrar un producto |
| PUT | /productos/{id} | Reemplazar sus datos y conservar la imagen |
| DELETE | /productos/{id} | Eliminar el registro |
| POST | /productos/{id}/imagen | Subir una imagen a Cloudinary |

## Ejemplo en Postman

Para crear una categoría, selecciona `POST`, usa `http://127.0.0.1:5000/api/categorias` y envía este contenido en **Body → raw → JSON**.

```json
{"nombre": "Accesorios"}
```

Si el nombre está disponible, la API responde con `201 Created` y devuelve el identificador y el nombre de la categoría.

## Pruebas realizadas

Se confirmó la conexión directa a Neon por el puerto `5432` desde otra red. Se verificaron la migración y los 10 endpoints, incluida la subida de una imagen a Cloudinary y el almacenamiento de su URL en Neon. Al consultar un producto eliminado, la API respondió con `404`.
