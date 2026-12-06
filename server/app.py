from flask import Flask, make_response
from flask_migrate import Migrate

from server.models import *
from server.schema import ExerciseSchema, WorkoutSchema

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)

db.init_app(app)

# Define Routes here

@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()

    workout_schema = WorkoutSchema(many=True)

    return make_response(workout_schema.dump(workouts), 200)


@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    workout = db.session.get(Workout, id)

    if workout is None:
        return make_response({"error": "Workout not found"}, 404)

    workout_schema = WorkoutSchema()

    return make_response(workout_schema.dump(workout), 200)

@app.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()
    exercise_schema = ExerciseSchema(many=True)

    return make_response(exercise_schema.dump(exercises), 200)

@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):
    exercise = db.session.get(Exercise, id)

    if exercise is None:
        return make_response({"error": "Exercise not found"}, 404)

    exercise_schema = ExerciseSchema()

    return make_response(exercise_schema.dump(exercise), 200)

if __name__ == '__main__':
    app.run(port=5555, debug=True)