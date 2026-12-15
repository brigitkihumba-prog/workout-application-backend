from flask import Flask, make_response, request
from flask_migrate import Migrate

from marshmallow import ValidationError

from server.models import db, Exercise, Workout, WorkoutExercise
from server.schema import (
    ExerciseSchema,
    WorkoutSchema,
    WorkoutExerciseSchema,
    ExerciseDetailSchema
)

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)

db.init_app(app)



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

    exercise_schema = ExerciseDetailSchema()

    return make_response(exercise_schema.dump(exercise), 200)


@app.route('/workouts', methods=['POST'])
def create_workout():

    data = request.get_json(silent=True) or {}
    workout_schema = WorkoutSchema()

    try:
        workout_data = workout_schema.load(data)
    except ValidationError as error:
        return make_response({"errors": error.messages}, 400)

    workout = Workout(**workout_data)
    db.session.add(workout)
    db.session.commit()

    return make_response(workout_schema.dump(workout), 201)


@app.route('/exercises', methods=['POST'])
def create_exercise():

    data = request.get_json(silent=True) or {}
    exercise_schema = ExerciseSchema()

    try:
        exercise_data = exercise_schema.load(data)
    except ValidationError as error:
        return make_response({"errors": error.messages}, 400)

    exercise = Exercise(**exercise_data)
    
    db.session.add(exercise)
    db.session.commit()

    return make_response(exercise_schema.dump(exercise), 201)


@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = db.session.get(Workout, id)

    if workout is None:
        return make_response({"error": "Workout not found"}, 404)

    db.session.delete(workout)
    db.session.commit()

    return make_response({}, 204)


@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = db.session.get(Exercise, id)

    if exercise is None:
        return make_response({"error": "Exercise not found"}, 404)

    db.session.delete(exercise)
    db.session.commit()

    return make_response({}, 204)


@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    workout = db.session.get(Workout, workout_id)
    exercise = db.session.get(Exercise, exercise_id)

    if workout is None:
        return make_response({"error": "Workout not found"}, 404)

    if exercise is None:
        return make_response({"error": "Exercise not found"}, 404)

    data = request.get_json(silent=True) or {}
    data["workout_id"] = workout_id
    data["exercise_id"] = exercise_id

    workout_exercise_schema = WorkoutExerciseSchema()

    try:
        workout_exercise_data = workout_exercise_schema.load(data)
    except ValidationError as error:
        return make_response({"errors": error.messages}, 400)

    workout_exercise = WorkoutExercise(**workout_exercise_data)
    db.session.add(workout_exercise)
    db.session.commit()

    return make_response(workout_exercise_schema.dump(workout_exercise), 201)


if __name__ == '__main__':
    app.run(port=5555, debug=True)
