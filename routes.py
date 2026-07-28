from flask import jsonify, request

from app import app
from models import Exercise, Workout, WorkoutExercise, db


@app.get('/')
def index():
    return jsonify({"message": "Workout Tracker API is running."}), 200


@app.get('/exercises')
def get_exercises():
    exercises = Exercise.query.all()
    return jsonify([
        {
            "id": exercise.id,
            "name": exercise.name,
            "category": exercise.category,
            "equipment_needed": exercise.equipment_needed,
        }
        for exercise in exercises
    ]), 200


@app.get('/exercises/<int:exercise_id>')
def get_exercise(exercise_id):
    exercise = Exercise.query.get(exercise_id)
    if not exercise:
        return jsonify({"error": "Exercise not found."}), 404

    return jsonify({
        "id": exercise.id,
        "name": exercise.name,
        "category": exercise.category,
        "equipment_needed": exercise.equipment_needed,
    }), 200

@app.post('/exercises')
def create_exercise():
    data = request.get_json()

    exercise = Exercise(
        name=data.get("name"),
        category=data.get("category"),
        equipment_needed=data.get("equipment_needed", False),
    )

    db.session.add(exercise)
    db.session.commit()

    return jsonify({
        "id": exercise.id,
        "name": exercise.name,
        "category": exercise.category,
        "equipment_needed": exercise.equipment_needed,
    }), 201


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
    return jsonify([
        {
            "id": workout.id,
            "date": workout.date,
            "notes": workout.notes,
        }
        for workout in workouts
    ]), 200


@app.get('/workouts/<int:workout_id>')
def get_workout(workout_id):
    workout = Workout.query.get(workout_id)
    if not workout:
        return jsonify({"error": "Workout not found."}), 404
        
    return jsonify({
        "id": workout.id,
        "date": workout.date,
        "notes": workout.notes,
    }), 200


@app.post('/workouts')
def create_workout():
    data = request.get_json()

    workout = Workout(notes=data.get("notes"))

    db.session.add(workout)
    db.session.commit()

    return jsonify({
        "id": workout.id,
        "date": workout.date,
        "notes": workout.notes,
    }), 201


@app.delete('/workouts/<int:workout_id>')
def delete_workout(workout_id):
    workout = Workout.query.get(workout_id)
    if not workout:
        return jsonify({"error": "Workout not found."}), 404

    db.session.delete(workout)
    db.session.commit()

    return jsonify({}), 204