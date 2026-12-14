# Tienda API Flask

Proyecto final del módulo 02 de Backend TECSUP. Basado en la [plantilla del docente](https://github.com/arnoldbgm/Flask-boilerplate).

## Instalación en PowerShell

Con Python 3.12 o superior, desde la carpeta del proyecto ejecuta lo siguiente.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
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

Si los registros ya existen, consulta sus identificadores con GET. Para una base vacía, crea una categoría con `{"nombre":"Accesorios"}` y una marca con `{"nombre":"Nube"}`. Usa los identificadores recibidos en el cuerpo JSON de POST o PUT de productos.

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

## Verificación con Neon y Cloudinary

La ejecución normal con psycopg2 requiere acceso a Neon por el puerto TCP 5432. Puedes comprobar la conectividad en PowerShell con 'Test-NetConnection HOST_DE_NEON -Port 5432', reemplazando HOST_DE_NEON solo por el nombre del servidor.

En la red de prueba, el puerto 5432 agotó el tiempo de espera. Para las pruebas se usó un adaptador temporal con WebSocket cifrado hacia Neon por el puerto 443. El adaptador quedó fuera del repositorio. Para ejecutar los comandos de instalación y arranque usa una red con acceso al puerto 5432 de Neon.

Se probaron las diez operaciones con el cliente de pruebas de Flask y los servicios reales.

- Alembic aplicó la revisión **def77d37993c**. El esquema coincidió con los modelos y se verificaron las dos claves foráneas.
- Se crearon y listaron una categoría y una marca. Se registró, listó y consultó un teclado y se actualizó su stock de 10 a 8.
- Cloudinary recibió un PNG de prueba. Una consulta SQL desde una conexión nueva confirmó que la URL guardada en Neon era la misma que devolvió Cloudinary. La descarga respondió con HTTP 200 e image/png.
- Se eliminó un segundo producto temporal. La consulta posterior devolvió HTTP 404 y el producto desapareció del listado.
