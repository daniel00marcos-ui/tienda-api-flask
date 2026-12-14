import os
import cloudinary.uploader
from cloudinary.exceptions import Error
from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from db import db
from models import CategoriaModel, MarcaModel, ProductoModel
from schemas.producto import ProductoCreate, ProductoResponse
from utils.helpers import datos_invalidos


def respuesta(producto):
    return ProductoResponse.model_validate(producto).model_dump(mode="json")


def guardar(producto):
    try:
        datos = ProductoCreate.model_validate(request.get_json(silent=True))
    except ValidationError as error:
        return datos_invalidos(error)

    if not db.session.get(CategoriaModel, datos.categoria_id):
        return {"msg": "La categoría no existe"}, 400
    if not db.session.get(MarcaModel, datos.marca_id):
        return {"msg": "La marca no existe"}, 400

    nuevo = producto.id is None
    for campo, valor in datos.model_dump().items():
        setattr(producto, campo, valor)
    db.session.add(producto)
    db.session.commit()
    return respuesta(producto), 201 if nuevo else 200


class ProductoResource(Resource):
    def get(self):
        productos = ProductoModel.query.order_by(ProductoModel.id).all()
        return [respuesta(p) for p in productos], 200

    def post(self):
        return guardar(ProductoModel())


class ProductoDetalleResource(Resource):
    def get(self, id):
        producto = db.session.get(ProductoModel, id)
        if not producto:
            return {"msg": "Producto no encontrado"}, 404
        return respuesta(producto), 200

    def put(self, id):
        producto = db.session.get(ProductoModel, id)
        if not producto:
            return {"msg": "Producto no encontrado"}, 404
        return guardar(producto)

    def delete(self, id):
        producto = db.session.get(ProductoModel, id)
        if not producto:
            return {"msg": "Producto no encontrado"}, 404
        db.session.delete(producto)
        db.session.commit()
        return {"msg": "Producto eliminado"}, 200


class ProductoImagenResource(Resource):
    def post(self, id):
        producto = db.session.get(ProductoModel, id)
        if not producto:
            return {"msg": "Producto no encontrado"}, 404

        imagen = request.files.get("imagen")
        if not imagen or not imagen.mimetype.startswith("image/"):
            return {"msg": "Envía una imagen en el campo imagen"}, 400
        if not os.getenv("CLOUDINARY_URL"):
            return {"msg": "Falta configurar Cloudinary"}, 503

        try:
            resultado = cloudinary.uploader.upload(imagen, resource_type="image")
        except (Error, ValueError):
            return {"msg": "No se pudo subir la imagen a Cloudinary"}, 502

        producto.imagen_url = resultado["secure_url"]
        db.session.commit()
        return respuesta(producto), 200
