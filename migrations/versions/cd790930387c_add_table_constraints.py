"""add table constraints

Revision ID: cd790930387c
Revises: 1e0cc153b374
Create Date: 2026-07-28 17:29:05.882149

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'cd790930387c'
down_revision = '1e0cc153b374'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('exercises', schema=None) as batch_op:
        batch_op.create_unique_constraint('uq_exercise_name', ['name'])
        batch_op.create_check_constraint(
            'ck_exercise_category_not_empty', 'length(category) > 0'
        )

    with op.batch_alter_table('workout_exercises', schema=None) as batch_op:
        batch_op.create_check_constraint(
            'ck_workout_exercise_sets_positive', 'sets > 0'
        )
        batch_op.create_check_constraint(
            'ck_workout_exercise_reps_positive', 'reps > 0'
        )


def downgrade():
    with op.batch_alter_table('workout_exercises', schema=None) as batch_op:
        batch_op.drop_constraint('ck_workout_exercise_reps_positive', type_='check')
        batch_op.drop_constraint('ck_workout_exercise_sets_positive', type_='check')

    with op.batch_alter_table('exercises', schema=None) as batch_op:
        batch_op.drop_constraint('ck_exercise_category_not_empty', type_='check')
        batch_op.drop_constraint('uq_exercise_name', type_='unique')