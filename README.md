# Workout Tracker API

A Flask + SQLAlchemy + Marshmallow backend for a workout tracking application used by personal trainers. It tracks reusable **Exercises**, **Workouts**, and the specific sets/reps/duration performed for each exercise within a workout.

## Description

- **Exercise** — a reusable exercise definition (name, category, whether equipment is needed). The same exercise can be used across many workouts.
- **Workout** — a single workout session (date, notes).
- **WorkoutExercise** — the join between a Workout and an Exercise for that session, storing `sets`, `reps`, and optional `duration_seconds`.

A Workout has many Exercises through WorkoutExercise, and an Exercise can belong to many Workouts through WorkoutExercise.

## Installation

1. Clone the repo and move into it:
```bash
   git clone <your-repo-url>
   cd workout-app
```
2. Install dependencies with Pipenv:
```bash
   pipenv install
   pipenv shell
```
3. Set up the database:
```bash
   flask db init      # only needed the very first time
   flask db upgrade
```
4. Seed example data:
```bash
   python seed.py
```

## Running the app

```bash
flask run
```

The API will be available at `http://127.0.0.1:5000` (or the port shown in your terminal).

## Endpoints

| Method | Endpoint                    | Description                                                        |
|--------|------------------------------|---------------------------------------------------------------------|
| GET    | `/`                           | Health check — confirms the API is running                          |
| GET    | `/exercises`                   | List all exercises                                                    |
| GET    | `/exercises/<id>`                | Get a single exercise by id                                             |
| POST   | `/exercises`                       | Create an exercise. Body: `{ "name": "...", "category": "...", "equipment_needed": false }` |
| DELETE | `/exercises/<id>`                    | Delete an exercise (and its linked workout_exercise records)              |
| GET    | `/workouts`                            | List all workouts                                                           |
| GET    | `/workouts/<id>`                          | Get a single workout by id, including its attached exercises                  |
| POST   | `/workouts`                                  | Create a workout. Body: `{ "notes": "..." }` (date defaults automatically)      |
| DELETE | `/workouts/<id>`                                | Delete a workout (and its linked workout_exercise records)                       |
| POST   | `/workouts/<id>/exercises`                         | Attach an existing exercise to a workout. Body: `{ "exercise_id": 1, "sets": 3, "reps": 10, "duration_seconds": null }` |

Valid `category` values: `cardio`, `strength`, `flexibility`, `balance`.

### Validation layers

- **Table constraints** (`models.py`): unique exercise name, non-empty category, positive `sets`/`reps`.
- **Model validations** (`@validates` in `models.py`): exercise name required/trimmed/length-checked, category whitelist, positive sets/reps.
- **Schema validations** (`schemas.py`, Marshmallow): required fields, string length limits, category whitelist, numeric range checks.

## Project structure

workout-app/
├── app.py 
├── models.py 
├── schemas.py 
├── routes.py 
├── seed.py 
├── migrations
├── Pipfile
└── README.md

## Tech stack

- Flask 2.2.2
- Flask-SQLAlchemy 3.0.3
- Flask-Migrate 3.1.0
- Marshmallow 3.20.1

## Author

Mark Wainaina

[GitHub repository](https://github.com/1999272/Summative-Lab-Flask-SQLAlchemy-Workout-Application-Backend)