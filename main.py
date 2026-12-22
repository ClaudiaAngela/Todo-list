from flask import Flask, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import SelectField, StringField
from wtforms.validators import DataRequired

app = Flask(__name__)
app.config["SECRET_KEY"] = "8BYkEfBA606donzWlSihBXox7C0sKR6b"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"

db = SQLAlchemy(app)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="todo")  # todo, doing, done


class TaskForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired()])
    status = SelectField(
        "Status",
        choices=[("todo", "To Do"), ("doing", "Doing"), ("done", "Done")],
        default="todo",
    )


@app.route("/")
def index():
    tasks = Task.query.order_by(Task.id.desc()).all()
    form = TaskForm()
    return render_template("index.html", tasks=tasks, form=form)


@app.route("/add", methods=["POST"])
def add_task():
    form = TaskForm()
    if form.validate_on_submit():
        new_task = Task(
            title=form.title.data.strip(),
            status=form.status.data,
        )
        db.session.add(new_task)
        db.session.commit()
    return redirect(url_for("index"))


@app.route("/move/<int:task_id>/<new_status>", methods=["POST"])
def move_task(task_id, new_status):
    if new_status in {"todo", "doing", "done"}:
        task = Task.query.get_or_404(task_id)
        task.status = new_status
        db.session.commit()
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)