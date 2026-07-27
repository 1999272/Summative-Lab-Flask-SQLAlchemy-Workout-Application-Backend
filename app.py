from flask import Flask
from flask_migrate import Migrate

from models import db

app = Flask(__name__)