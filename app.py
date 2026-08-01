from flask import request, make_response, jsonify
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

from config import app, db
from models import Workout, Exercise, WorkoutExercise
from schemas import (
    workout_schema, workouts_schema,
    exercise_schema, exercises_schema,
    workout_exercise_schema
)


@app.route("/")
def index():
    return "Workout Tracker API is running"


@app.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()
    return jsonify(workouts_schema.dump(workouts)), 200


@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = Workout.query.get(id)
    if not workout:
        return make_response(jsonify({"error": "Workout not found"}), 404)
    return jsonify(workout_schema.dump(workout)), 200


@app.route("/workouts", methods=["POST"])
def create_workout():
    data = request.get_json()
    try:
        workout = workout_schema.load(data, session=db.session)
        db.session.add(workout)
        db.session.commit()
        return jsonify(workout_schema.dump(workout)), 201
    except ValidationError as err:
        return make_response(jsonify({"errors": err.messages}), 400)
    except (ValueError, IntegrityError) as err:
        db.session.rollback()
        return make_response(jsonify({"error": str(err)}), 400)


@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = Workout.query.get(id)
    if not workout:
        return make_response(jsonify({"error": "Workout not found"}), 404)
    db.session.delete(workout)
    db.session.commit()
    return make_response(jsonify({}), 204)


@app.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()
    return jsonify(exercises_schema.dump(exercises)), 200


@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = Exercise.query.get(id)
    if not exercise:
        return make_response(jsonify({"error": "Exercise not found"}), 404)
    return jsonify(exercise_schema.dump(exercise)), 200


@app.route("/exercises", methods=["POST"])
def create_exercise():
    data = request.get_json()
    try:
        exercise = exercise_schema.load(data, session=db.session)
        db.session.add(exercise)
        db.session.commit()
        return jsonify(exercise_schema.dump(exercise)), 201
    except ValidationError as err:
        return make_response(jsonify({"errors": err.messages}), 400)
    except (ValueError, IntegrityError) as err:
        db.session.rollback()
        return make_response(jsonify({"error": str(err)}), 400)


@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = Exercise.query.get(id)
    if not exercise:
        return make_response(jsonify({"error": "Exercise not found"}), 404)
    db.session.delete(exercise)
    db.session.commit()
    return make_response(jsonify({}), 204)


@app.route("/workouts/<int:id>/exercises", methods=["POST"])
def add_exercise_to_workout(id):
    workout = Workout.query.get(id)
    if not workout:
        return make_response(jsonify({"error": "Workout not found"}), 404)

    data = request.get_json()
    exercise_id = data.get("exercise_id")
    exercise = Exercise.query.get(exercise_id)
    if not exercise:
        return make_response(jsonify({"error": "Exercise not found"}), 404)

    try:
        workout_exercise = WorkoutExercise(
            workout_id=id,
            exercise_id=exercise_id,
            sets=data.get("sets"),
            reps=data.get("reps"),
            duration=data.get("duration")
        )
        db.session.add(workout_exercise)
        db.session.commit()
        return jsonify(workout_exercise_schema.dump(workout_exercise)), 201
    except (ValueError, IntegrityError) as err:
        db.session.rollback()
        return make_response(jsonify({"error": str(err)}), 400)


if __name__ == "__main__":
    app.run(port=5555, debug=True)
