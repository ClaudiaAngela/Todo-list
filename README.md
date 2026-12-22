# Todo-list

A simple Kanban board web application built with Python, Flask, SQLAlchemy, Flask-WTF, and Bootstrap 5. Tasks are stored in SQLite and organized into **To Do**, **Doing**, and **Done** columns.

## Features
- Add new tasks with a chosen status (`todo`, `doing`, `done`)
- Move tasks between columns using `POST` actions
- Delete tasks from any column
- Persistent storage using SQLite (`instance/todo.db`)

## Project Structure
```text
.
├── main.py
├── requirements.txt
└── templates/
    └── index.html
```

## Setup & Run

1. Create and activate a virtual environment (`.venv`).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python main.py
   ```
4. Open `http://127.0.0.1:5000/` in your browser.
