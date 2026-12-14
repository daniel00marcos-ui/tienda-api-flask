from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError
from db import db
from models import MarcaModel
from schemas.marca import MarcaCreate, MarcaResponse
from utils.helpers import datos_invalidos


class MarcaResource(Resource):
    def get(self):
        filas = MarcaModel.query.order_by(MarcaModel.id).all()
        return [MarcaResponse.model_validate(f).model_dump() for f in filas], 200

    def post(self):
        try:
            datos = MarcaCreate.model_validate(request.get_json(silent=True))
        except ValidationError as error:
            return datos_invalidos(error)

        marca = MarcaModel(nombre=datos.nombre)
        db.session.add(marca)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return {"msg": "El nombre ya existe"}, 409
        return MarcaResponse.model_validate(marca).model_dump(), 201
