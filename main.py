from flask import Flask, redirect, render_template, request, url_for  # Import core Flask helpers for routing, rendering, and redirects
from flask_sqlalchemy import SQLAlchemy  # Import SQLAlchemy extension for ORM database access
from flask_wtf import FlaskForm  # Import base class for WTForms integration in Flask
from wtforms import SelectField, StringField  # Import dropdown and text input form fields
from wtforms.validators import DataRequired  # Import validator to require non-empty input

app = Flask(__name__)  # Initialize the Flask application instance
app.config["SECRET_KEY"] = "8BYkEfBA606donzWlSihBXox7C0sKR6b"  # Set secret key used for CSRF protection and sessions
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"  # Configure SQLite database file location

db = SQLAlchemy(app)  # Bind SQLAlchemy to the Flask app


class Task(db.Model):  # Define the database model representing a Kanban card
    id = db.Column(db.Integer, primary_key=True)  # Unique auto-incrementing primary key
    title = db.Column(db.String(200), nullable=False)  # Task text, required (non-null)
    status = db.Column(db.String(20), nullable=False, default="todo")  # Column status: todo, doing, or done


class TaskForm(FlaskForm):  # Define the web form used to create new tasks
    title = StringField("Title", validators=[DataRequired()])  # Required text field for the task title
    status = SelectField(  # Dropdown field for selecting the initial column
        "Status",  # Label displayed for the select field
        choices=[("todo", "To Do"), ("doing", "Doing"), ("done", "Done")],  # Available status options
        default="todo",  # Default selected column
    )


@app.route("/")  # Map root URL to the board view
def index():  # View function for rendering the Kanban board
    tasks = Task.query.order_by(Task.id.desc()).all()  # Fetch all tasks ordered newest-first
    form = TaskForm()  # Instantiate an empty task form for the template
    return render_template("index.html", tasks=tasks, form=form)  # Render HTML with tasks and form


@app.route("/add", methods=["POST"])  # Route accepting POST requests to create a task
def add_task():  # Handler for adding a new task
    form = TaskForm()  # Bind incoming POST data to the form
    if form.validate_on_submit():  # Verify CSRF token and required fields
        new_task = Task(  # Create a new Task record
            title=form.title.data.strip(),  # Trim surrounding whitespace from the title
            status=form.status.data,  # Assign chosen column status
        )  # Finish Task instantiation
        db.session.add(new_task)  # Stage the new task in the database session
        db.session.commit()  # Persist changes to SQLite
    return redirect(url_for("index"))  # Redirect back to the board (PRG pattern)


@app.route("/move/<int:task_id>/<new_status>", methods=["POST"])  # Route to move a task between columns
def move_task(task_id, new_status):  # Handler receiving task ID and target column
    if new_status in {"todo", "doing", "done"}:  # Allow only valid Kanban statuses
        task = Task.query.get_or_404(task_id)  # Load task by ID or return 404 if missing
        task.status = new_status  # Update the task's column status
        db.session.commit()  # Save the updated status to the database
    return redirect(url_for("index"))  # Redirect back to the board


@app.route("/delete/<int:task_id>", methods=["POST"])  # Route to delete a task by ID
def delete_task(task_id):  # Handler for removing a task
    task = Task.query.get_or_404(task_id)  # Load task by ID or return 404 if missing
    db.session.delete(task)  # Mark the task for deletion
    db.session.commit()  # Commit deletion to SQLite
    return redirect(url_for("index"))  # Redirect back to the board


if __name__ == "__main__":  # Run only when executing this file directly
    with app.app_context():  # Enter Flask application context for DB operations
        db.create_all()  # Create database tables if they do not exist yet
    app.run(debug=True)  # Start the development server with debug mode enabled