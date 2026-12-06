from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint
from sqlalchemy.orm import validates

db = SQLAlchemy()

# Define Models here
class Exercise(db.Model):
    __tablename__ = 'exercises'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    category = db.Column(db.String, nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False)

    workout_exercises = db.relationship("WorkoutExercise", back_populates="exercise", cascade="all, delete-orphan")
    @validates("name")
    def validate_name(self, key, name):
        if not value or not value.strip():
            raise ValueError("Exercise name cannot be empty.")
        return value.strip()
    @validates("category")
    def validate_category(self, key, value):
        if not value or not value.strip():
            raise ValueError("Exercise category cannot be empty.")
        return value.strip()


class Workout(db.Model):
    __tablename__ = 'workouts'

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)

    __table_args__ = (
        db.CheckConstraint("duration_minutes > 0", name="check_workout_duration"),
    )

    workout_exercises = db.relationship("WorkoutExercise", back_populates="workout", cascade="all, delete-orphan")
    @validates("duration_minutes")
    def validate_duration_minutes(self, key, value):
        if  value <= 0:
            raise ValueError("Workout duration must be greater than zero")
        return value


class WorkoutExercise(db.Model):
    __tablename__ = 'workout_exercises'

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    sets = db.Column(db.Integer)
    reps = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    __table_args__ = (
        CheckConstraint("reps IS NULL OR reps > 0", name="check_reps"),
        CheckConstraint("sets IS NULL OR sets > 0", name="check_sets"),
        CheckConstraint("duration_seconds IS NULL OR duration_seconds > 0", name="check_duration_seconds"),
    )

    workout = db.relationship("Workout", back_populates="workout_exercises")
    exercise = db.relationship("Exercise", back_populates="workout_exercises")
    @validates("sets", "reps", "duration_seconds")
    def validate_exercise_details(self, key, value):
        if value is not None and value <= 0:
            raise ValueError(f"{key} must be greater than zero")
        return value