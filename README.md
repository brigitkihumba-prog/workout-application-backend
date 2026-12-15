## Workout Application Backend
# Description
This is a workout tracking backend application built using Python and Flask. It allows users to manage workouts, exercises, and the exercises performed during each workout.The application uses SQLAlchemy to manage database records and Flask-Migrate to handle database migrations. Marshmallow is used to validate incoming data and serialize database records into JSON responses.
# Features
- Create and view workouts.
- Retrieve individual workouts using their IDs.
- Create and view exercises.
- Retrieve individual exercises using their IDs.
- Delete workouts and exercises.
- Add exercises to existing workouts.
- Store sets, repetitions, and exercise duration.
- Validate incoming data before saving it.
- Automatically delete associated workout exercise records when a workout or exercise is deleted.
- Manage database changes using Flask-Migrate.
- Populate the database with sample data using a seed file.
# Technologies Used
- Python
- Flask 2.2.2
- Flask-SQLAlchemy 3.0.3
- Flask-Migrate 3.1.0
- SQLAlchemy
- Marshmallow 3.20.1
- SQLite
- Werkzeug 2.2.2
- Pipenv
# Database Models
The application contains three database models:
### Exercise
Stores information about individual exercises.
- id
- name
- category
- equipment_needed
### Workout
Stores information about workout sessions.
- id
- date
- duration_minutes
- notes
### WorkoutExercise
Connects workouts and exercises through a many-to-many relationship.It stores additional information about each exercise performed during a workout:
- id
- workout_id
- exercise_id
- sets
- reps
- duration_seconds

# Installation
1. Clone the repository
git clone https://github.com/brigitkihumba-prog/workout-application-backend.git

2. Navigate into the project directory
cd workout-application-backend

3. Install the dependencies
pipenv install

4. Activate the virtual environment
pipenv shell

# Database Setup
The application uses SQLite to store workout and exercise information.After installing the project dependencies, apply the existing database migrations:
- pipenv run flask --app server.app db upgrade

This creates the database tables using the migration files included in the project.If changes are made to the database models during development, generate a new migration using:
- pipenv run flask --app server.app db migrate -m "Describe database changes"

Then apply the migration:

- pipenv run flask --app server.app db upgrade
# Running the Application
To start the Flask appplication,run:

- '''bash
pipenv run python -m server.app
'''

The application will run at:
http://127.0.0.1:5555/
# Seeding the Database
The project includes a seed file that creates sample exercises, a sample workout, and workout exercise records.Run the following command from the project directory:

- pipenv run python -m server.seed

Start the Flask development server using:
- pipenv run flask --app server.app run --port 5555

The application will be available at:

http://127.0.0.1:5555

API requests can be sent using tools such as curl or Postman.

# API Endpoints
The application provides the following RESTful API endpoints.

Method| Endpoint| Description
GET| "/workouts"| Retrieves all workouts.
GET| "/workouts/<id>"| Retrieves one workout by ID, including its associated exercises.
POST| "/workouts"| Creates a new workout.
DELETE| "/workouts/<id>"| Deletes a workout and its associated workout exercise records.
GET| "/exercises"| Retrieves all exercises.
GET| "/exercises/<id>"| Retrieves one exercise by ID.
POST| "/exercises"| Creates a new exercise.
DELETE| "/exercises/<id>"| Deletes an exercise and its associated workout exercise records.
POST| "/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises"| Adds an exercise to a workout.

# Using the API

1. Retrieve all workouts

curl http://127.0.0.1:5555/workouts
Returns a list of workouts and their associated exercises.

2. Retrieve one workout

curl http://127.0.0.1:5555/workouts/1
Returns the workout matching the supplied ID.

3. Create a workout

curl -X POST http://127.0.0.1:5555/workouts \
-H "Content-Type: application/json" \
-d '{"date":"2026-12-07","duration_minutes":30,"notes":"Evening workout"}'
Creates a workout using the supplied date, duration, and notes.

4. Retrieve all exercises

curl http://127.0.0.1:5555/exercises
Returns all exercises stored in the database.

5. Retrieve one exercise

curl http://127.0.0.1:5555/exercises/1
Returns the exercise matching the supplied ID.

6. Create an exercise

curl -X POST http://127.0.0.1:5555/exercises \
-H "Content-Type: application/json" \
-d '{"name":"Plank","category":"Core","equipment_needed":false}'
Creates a new exercise.

7. Add an exercise to a workout

curl -X POST http://127.0.0.1:5555/workouts/1/exercises/1/workout_exercises \
-H "Content-Type: application/json" \
-d '{"sets":4,"reps":15,"duration_seconds":30}'
Connects an existing exercise to an existing workout and stores its sets, repetitions, and duration.

8. Delete a workout

curl -X DELETE http://127.0.0.1:5555/workouts/1
Deletes the selected workout and its associated workout exercise records.

9. Delete an exercise

curl -X DELETE http://127.0.0.1:5555/exercises/1
Deletes the selected exercise and its associated workout exercise records.

# Running Tests
If the project test suite is available, run:
- pipenv run pytest

Author
Brigit Kihumba