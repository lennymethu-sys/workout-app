from datetime import date
from sqlalchemy.orm import validates
from sqlalchemy import CheckConstraint
from config import db


class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    date = db.Column(db.Date, nullable=False, default=date.today)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan"
    )

    @validates("name")
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("Workout name cannot be empty")
        return value

    def __repr__(self):
        return f"<Workout {self.id}: {self.name}>"


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)
    category = db.Column(db.String, nullable=False)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan"
    )

    ALLOWED_CATEGORIES = ["strength", "cardio", "flexibility", "balance"]

    @validates("name")
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("Exercise name cannot be empty")
        return value

    @validates("category")
    def validate_category(self, key, value):
        if value not in self.ALLOWED_CATEGORIES:
            raise ValueError(f"Category must be one of {self.ALLOWED_CATEGORIES}")
        return value

    def __repr__(self):
        return f"<Exercise {self.id}: {self.name}>"


class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"
    __table_args__ = (
        CheckConstraint("sets > 0", name="check_sets_positive"),
        CheckConstraint("reps > 0", name="check_reps_positive"),
    )

    id = db.Column(db.Integer, primary_key=True)
    sets = db.Column(db.Integer, nullable=False)
    reps = db.Column(db.Integer, nullable=False)
    duration = db.Column(db.Integer)

    workout_id = db.Column(db.Integer, db.ForeignKey("workouts.id"), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id"), nullable=False)

    workout = db.relationship("Workout", back_populates="workout_exercises")
    exercise = db.relationship("Exercise", back_populates="workout_exercises")

    @validates("sets", "reps")
    def validate_positive(self, key, value):
        if value is None or value <= 0:
            raise ValueError(f"{key} must be greater than 0")
        return value

    @validates("duration")
    def validate_duration(self, key, value):
        if value is not None and value < 0:
            raise ValueError("duration cannot be negative")
        return value

    def __repr__(self):
        return f"<WorkoutExercise workout={self.workout_id} exercise={self.exercise_id}>"
