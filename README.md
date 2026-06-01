This is a python backend project.

- Python version - Python 3.12.6
- DB used : Publicly available DVDRental database. Schema was modified to add a new table named film-reviews.
- Web framework used : FASTAPI

Directions for setting up the project.
- Create virtual env.
- Install requirements by running 'pip install -r requirements.txt' from project root directory.
- Ensure that postgresql is installed in your system.
- Run scripts/setup_db.py
    Prerequisites:
    - PostgreSQL client tools (createdb, pg_restore) must be on PATH.
    - A running PostgreSQL server with a user that has permission to create databases.
- Uprade alembic to add the film-review table.
- Run 'uvicorn app.main:app --reload' in the terminal. Go to http://127.0.0.1:8000/docs


Comments:
 - Tests are yet to be added.
 - It might have been better to do the DB setup via Docker.