from datetime import date
from config import app, db
from models import Workout, Exercise, WorkoutExercise

with app.app_context():
    print("Clearing existing data...")
    WorkoutExercise.query.delete()
    Exercise.query.delete()
    Workout.query.delete()

    print("Seeding exercises...")
    push_up = Exercise(name="Push-up", category="strength")
    squat = Exercise(name="Squat", category="strength")
    plank = Exercise(name="Plank", category="strength")
    running = Exercise(name="Running", category="cardio")
    hamstring_stretch = Exercise(name="Hamstring Stretch", category="flexibility")

    db.session.add_all([push_up, squat, plank, running, hamstring_stretch])
    db.session.commit()

    print("Seeding workouts...")
    leg_day = Workout(name="Leg Day", date=date(2026, 8, 3))
    full_body = Workout(name="Full Body Circuit", date=date(2026, 8, 5))

    db.session.add_all([leg_day, full_body])
    db.session.commit()

    print("Seeding workout_exercises...")
    workout_exercises = [
        WorkoutExercise(workout_id=leg_day.id, exercise_id=squat.id, sets=4, reps=12),
        WorkoutExercise(workout_id=leg_day.id, exercise_id=hamstring_stretch.id, sets=1, reps=1, duration=60),
        WorkoutExercise(workout_id=full_body.id, exercise_id=push_up.id, sets=3, reps=15),
        WorkoutExercise(workout_id=full_body.id, exercise_id=plank.id, sets=3, reps=1, duration=45),
        WorkoutExercise(workout_id=full_body.id, exercise_id=running.id, sets=1, reps=1, duration=1200),
    ]
    db.session.add_all(workout_exercises)
    db.session.commit()

    print("Seeding complete!")
