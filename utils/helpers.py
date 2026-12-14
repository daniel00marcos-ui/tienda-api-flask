def datos_invalidos(error):
    return {
        "msg": "Datos inválidos",
        "errores": error.errors(include_input=False, include_context=False, include_url=False)
    }, 400
