from datetime import date

from server.app import app
from server.models import db, Exercise, Workout, WorkoutExercise


with app.app_context():

    # Create sample exercises
    exercises = [
        Exercise(name="Push-ups", category="Strength", equipment_needed=False),
        Exercise(name="Squats", category="Strength", equipment_needed=False),
        Exercise(name="Jumping Jacks", category="Cardio", equipment_needed=False),
    ]

    saved_exercises = []

    for exercise in exercises:
        existing = Exercise.query.filter_by(name=exercise.name).first()

        if existing:
            saved_exercises.append(existing)
        else:
            db.session.add(exercise)
            db.session.flush()
            saved_exercises.append(exercise)

    # Create sample workout
    workout = Workout.query.filter_by(
        notes="Sample workout created by seed"
    ).first()

    if not workout:
        workout = Workout(
            date=date.today(),
            duration_minutes=45,
            notes="Sample workout created by seed"
        )
        db.session.add(workout)
        db.session.flush()

    # Add exercises to the workout
    for exercise in saved_exercises:
        existing = WorkoutExercise.query.filter_by(
            workout_id=workout.id,
            exercise_id=exercise.id
        ).first()

        if not existing:
            workout_exercise = WorkoutExercise(
                workout_id=workout.id,
                exercise_id=exercise.id,
                sets=3,
                reps=12
            )
            db.session.add(workout_exercise)

    db.session.commit()

    print("Sample data added successfully!")