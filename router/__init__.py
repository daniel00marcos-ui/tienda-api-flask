from flask_restful import Api
from resources import CategoriaResource, MarcaResource
from resources import ProductoResource, ProductoDetalleResource, ProductoImagenResource


def register_routes(api: Api):
    api.add_resource(CategoriaResource, "/api/categorias")
    api.add_resource(MarcaResource, "/api/marcas")
    api.add_resource(ProductoResource, "/api/productos")
    api.add_resource(ProductoDetalleResource, "/api/productos/<int:id>")
    api.add_resource(ProductoImagenResource, "/api/productos/<int:id>/imagen")
