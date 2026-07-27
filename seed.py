from datetime import datetime, timedelta, UTC

from app import app, db
from models import Exercise, Workout, WorkoutExercise

with app.app_context():
    print("Seeding the database...")
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()
    db.session.commit()

    push_up = Exercise(name="Push-up", category="strength", equipment_needed=False)
    squat = Exercise(name="Squat", category="strength", equipment_needed=False)
    running = Exercise(name="Running", category="cardio", equipment_needed=False)
    leg_day = Workout(date=datetime.now(UTC) - timedelta(days=2), notes="Leg day session")
    cardio_day = Workout(date=datetime.now(UTC) - timedelta(days=1), notes="Morning cardio")

    db.session.add_all([push_up, squat, running])
    db.session.commit()
    db.session.add_all([leg_day, cardio_day])
    db.session.commit()

    workout_exercises = [
        WorkoutExercise(workout_id=leg_day.id, exercise_id=squat.id, sets=4, reps=12),
        WorkoutExercise(workout_id=cardio_day.id, exercise_id=running.id, sets=1, reps=1, duration_seconds=1800),
        WorkoutExercise(workout_id=leg_day.id, exercise_id=push_up.id, sets=3, reps=15),
    ]
    db.session.add_all(workout_exercises)
    db.session.commit()