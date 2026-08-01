from flask import jsonify, request
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

from app import app
from models import Exercise, Workout, WorkoutExercise, db
from schemas import (
    exercise_schema,
    exercises_schema,
    workout_schema,
    workouts_schema,
    workout_exercise_schema,
)


@app.get('/')
def index():
    return jsonify({"message": "Workout Tracker API is running."}), 200


@app.get('/exercises')
def get_exercises():
    exercises = Exercise.query.all()
    return jsonify(exercises_schema.dump(exercises)), 200


@app.get('/exercises/<int:exercise_id>')
def get_exercise(exercise_id):
    exercise = Exercise.query.get(exercise_id)
    if not exercise:
        return jsonify({"error": "Exercise not found."}), 404
    return jsonify(exercise_schema.dump(exercise)), 200

@app.post('/exercises')
def create_exercise():
    json_data = request.get_json(silent=True) or {}

    try:
        data = exercise_schema.load(json_data)
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400

    try:
        exercise = Exercise(**data)
        db.session.add(exercise)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "An exercise with that name already exists."}), 400
    except ValueError as err:
        db.session.rollback()
        return jsonify({"error": str(err)}), 400

    return jsonify(exercise_schema.dump(exercise)), 201


@app.delete('/exercises/<int:exercise_id>')
def delete_exercise(exercise_id):
    exercise = Exercise.query.get(exercise_id)
    if not exercise:
        return jsonify({"error": "Exercise not found."}), 404

    db.session.delete(exercise)
    db.session.commit()
    return jsonify({}), 204



@app.get('/workouts')
def get_workouts():
    workouts = Workout.query.all()
    return jsonify(workouts_schema.dump(workouts)), 200


@app.get('/workouts/<int:workout_id>')
def get_workout(workout_id):
    workout = Workout.query.get(workout_id)
    if not workout:
        return jsonify({"error": "Workout not found."}), 404
    return jsonify(workout_schema.dump(workout)), 200


@app.post('/workouts')
def create_workout():
    json_data = request.get_json(silent=True) or {}

    try:
        data = workout_schema.load(json_data, partial=True)
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400

    try:
        workout = Workout(**data)
        db.session.add(workout)
        db.session.commit()
    except ValueError as err:
        db.session.rollback()
        return jsonify({"error": str(err)}), 400

    return jsonify(workout_schema.dump(workout)), 201


@app.delete('/workouts/<int:workout_id>')
def delete_workout(workout_id):
    workout = Workout.query.get(workout_id)
    if not workout:
        return jsonify({"error": "Workout not found."}), 404

    db.session.delete(workout)
    db.session.commit()
    return jsonify({}), 204


@app.post('/workouts/<int:workout_id>/exercises')
def add_exercise_to_workout(workout_id):
    workout = Workout.query.get(workout_id)
    if not workout:
        return jsonify({"error": "Workout not found."}), 404

    json_data = request.get_json(silent=True) or {}

    try:
        data = workout_exercise_schema.load(json_data)
    except ValidationError as err:
        return jsonify({"errors": err.messages}), 400

    exercise = Exercise.query.get(data["exercise_id"])
    if not exercise:
        return jsonify({"error": "Exercise not found."}), 404

    try:
        workout_exercise = WorkoutExercise(
            workout_id=workout.id,
            exercise_id=exercise.id,
            sets=data["sets"],
            reps=data["reps"],
            duration_seconds=data.get("duration_seconds"),
        )
        db.session.add(workout_exercise)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Could not add exercise to workout."}), 400
    except ValueError as err:
        db.session.rollback()
        return jsonify({"error": str(err)}), 400

    return jsonify(workout_schema.dump(workout)), 201