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