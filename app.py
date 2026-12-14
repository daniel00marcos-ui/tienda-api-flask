import os
from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate
from flask_restful import Api
from db import db

load_dotenv()

import models
from router import register_routes

app = Flask(__name__, static_folder=None)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {"pool_pre_ping": True}
db.init_app(app)
migrate = Migrate(app, db)
api = Api(app)
register_routes(api)

if __name__ == "__main__":
    app.run()
