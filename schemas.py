from marshmallow import fields, validate
from config import ma
from models import Workout, Exercise, WorkoutExercise


class ExerciseSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Exercise
        load_instance = True
        include_fk = True

    name = ma.String(required=True, validate=validate.Length(min=1, max=80))
    category = ma.String(
        required=True,
        validate=validate.OneOf(Exercise.ALLOWED_CATEGORIES)
    )


class WorkoutExerciseSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = WorkoutExercise
        load_instance = True
        include_fk = True

    sets = ma.Integer(required=True, validate=validate.Range(min=1))
    reps = ma.Integer(required=True, validate=validate.Range(min=1))
    duration = ma.Integer(required=False, allow_none=True, validate=validate.Range(min=0))

    exercise = fields.Nested(ExerciseSchema, dump_only=True)


class WorkoutSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Workout
        load_instance = True

    name = ma.String(required=True, validate=validate.Length(min=1, max=80))
    date = ma.Date(required=True)

    workout_exercises = fields.Nested(
        WorkoutExerciseSchema, many=True, dump_only=True
    )


workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
