from flask import jsonify

from app import app
from models import Exercise, Workout, WorkoutExercise, db


@app.get('/')
def index():
    return jsonify({"message": "Workout Tracker API is running."}), 200