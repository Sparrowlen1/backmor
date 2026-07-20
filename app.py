from flask import Flask
from models import db
from flask_migrate import Migrate
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sp.db'
migrate = Migrate(app=app, db=db)
db.init_app(app=app)
