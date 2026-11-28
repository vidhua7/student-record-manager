# Student Record Manager

A small Flask application for managing student records in a local SQLite database. Add, search, edit, and delete records, and view the total number of students, average marks, and highest marks.

Each student record contains a name, roll number, branch, and marks. Search matches names, roll numbers, and branches.

## Requirements

- Python 3
- Flask

## Setup and run

Run these commands from the project directory:

```bash
python -m pip install Flask
python database.py
python app.py
```

The database initialization command creates the `students` table in `students.db` if it does not already exist. The app uses that SQLite file to store records.

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. Stop the development server with `Ctrl+C`.

## Using the app

- Use the form on the home page to add a student.
- Search by student name, roll number, or branch.
- Select **Edit** to update a student's details or **Delete** to remove a record.
- The summary cards show statistics for the students currently displayed.
