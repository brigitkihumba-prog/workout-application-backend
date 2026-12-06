from flask import Flask, make_response
from flask_migrate import Migrate

from server.models import *
from server.schema import WorkoutSchema

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)

db.init_app(app)

# Define Routes here
@app.route('/Workouts', methods=['GET'])
def get_workouts():
    workout_schema = WorkoutSchema(many=True)

    return make_response(workout_schema.dump(Workouts), 200)

if __name__ == '__main__':
    app.run(port=5555, debug=True)