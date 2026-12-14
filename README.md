# Tienda API Flask

Proyecto final del módulo 02 de Backend TECSUP. Basado en la [plantilla del docente](https://github.com/arnoldbgm/Flask-boilerplate).

## Instalación en PowerShell

Con Python 3.12 o superior, desde la carpeta del proyecto ejecuta lo siguiente.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Si ya tienes un archivo `.env`, conserva el existente. Configura `DATABASE_URL` con la cadena de conexión PostgreSQL de Neon con SSL y `CLOUDINARY_URL` con la URL de configuración de tu cuenta de Cloudinary. No compartas el archivo.

Aplica la migración incluida y ejecuta la API.

```powershell
.\.venv\Scripts\flask.exe db upgrade
.\.venv\Scripts\python.exe app.py
```

La URL base es `http://127.0.0.1:5000/api`.

## Rutas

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

Crea una categoría con `{"nombre":"Accesorios"}` y una marca con `{"nombre":"Nube"}`. Usa los identificadores recibidos en el cuerpo JSON de POST o PUT de productos.

```json
{
  "nombre": "Teclado",
  "descripcion": "Teclado USB",
  "precio": 59.90,
  "stock": 8,
  "categoria_id": 1,
  "marca_id": 1
}
```

Para subir la foto, selecciona **Body → form-data**, añade el campo `imagen` de tipo **File** y elige el archivo. La API guarda la URL segura en `imagen_url`. El precio se devuelve como texto decimal para conservar los centavos.

## Funcionamiento

`app.py` configura Flask y la conexión de `db.py`. El router asigna cada ruta a una clase de `resources`. Pydantic valida los datos con los esquemas de `schemas`. SQLAlchemy usa los modelos de `models` para leer o guardar los registros.

Cada producto pertenece a una categoría y una marca. Las claves foráneas permiten que varios productos compartan esos registros. Flask-Migrate usa Alembic para aplicar los cambios y registra la versión en la tabla técnica `alembic_version`.
