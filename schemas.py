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