from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError
from db import db
from models import CategoriaModel
from schemas.categoria import CategoriaCreate, CategoriaResponse
from utils.helpers import datos_invalidos


class CategoriaResource(Resource):
    def get(self):
        filas = CategoriaModel.query.order_by(CategoriaModel.id).all()
        return [CategoriaResponse.model_validate(f).model_dump() for f in filas], 200

    def post(self):
        try:
            datos = CategoriaCreate.model_validate(request.get_json(silent=True))
        except ValidationError as error:
            return datos_invalidos(error)

        categoria = CategoriaModel(nombre=datos.nombre)
        db.session.add(categoria)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return {"msg": "El nombre ya existe"}, 409
        return CategoriaResponse.model_validate(categoria).model_dump(), 201
