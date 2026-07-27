from datetime import datetime, timedelta

from app import app, db
from models import Exercise, Workout, WorkoutExercise

with app.app_context():
    print("Seeding the database...")

    push_up = Exercise(name="Push-up", category="strength", equipment_needed=False)
    squat = Exercise(name="Squat", category="strength", equipment_needed=False)
    running = Exercise(name="Running", category="cardio", equipment_needed=False)

    db.session.add_all([push_up, squat, running])
    db.session.commit()