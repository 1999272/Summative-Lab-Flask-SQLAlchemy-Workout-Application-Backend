from marshmallow import Schema, fields, validate


class ExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.String(
        required=True,
        validate=validate.Length(min=1, max=100, error="Name must be 1-100 characters.")
    )
    category = fields.String(
        required=True,
        validate=validate.OneOf(
            ["cardio", "strength", "flexibility", "balance"],
            error="Category must be one of: cardio, strength, flexibility, balance."
        )
    )
    equipment_needed = fields.Boolean(load_default=False)

    exercise_schema = ExerciseSchema()
    exercises_schema = ExerciseSchema(many=True)


class WorkoutExerciseSchema(Schema):
    id = fields.Integer(dump_only=True)
    workout_id = fields.Integer(dump_only=True)
    exercise_id = fields.Integer(required=True)
    sets = fields.Integer(
        required=True,
        validate=validate.Range(min=1, error="Sets must be at least 1.")
    )
    reps = fields.Integer(
        required=True,
        validate=validate.Range(min=1, error="Reps must be at least 1.")
    )
    duration_seconds = fields.Integer(
        required=False,
        allow_none=True,
        validate=validate.Range(min=1, error="Duration must be a positive number of seconds.")
    )
    


class WorkoutSchema(Schema):
    id = fields.Integer(dump_only=True)
    date = fields.DateTime(required=False)
    notes = fields.String(
        required=False,
        allow_none=True,
        validate=validate.Length(max=255, error="Notes must be 255 characters or fewer.")
    )
    workout_exercises = fields.Nested(WorkoutExerciseSchema, many=True, dump_only=True)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()