from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    conn = get_db()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return render_template("index.html", students=students)

@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"]
    roll = request.form["roll"]
    branch = request.form["branch"]
    marks = request.form["marks"]
    conn = get_db()
    conn.execute("INSERT INTO students VALUES (NULL, ?, ?, ?, ?)", (name, roll, branch, marks))
    conn.commit()
    conn.close()
    return redirect("/")
@app.route("/delete/<int:id>")
def delete_student(id):
    conn = get_db()
    conn.execute("DELETE FROM students WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")
@app.route("/search")
def search():
    query = request.args.get("q", "")
    conn = get_db()
    students = conn.execute(
        "SELECT * FROM students WHERE name LIKE ? OR roll_number LIKE ? OR branch LIKE ?",
        (f"%{query}%", f"%{query}%", f"%{query}%")
    ).fetchall()
    conn.close()
    return render_template("index.html", students=students, query=query)
@app.route("/edit/<int:id>")
def edit_student(id):
    conn = get_db()
    student = conn.execute("SELECT * FROM students WHERE id = ?", (id,)).fetchone()
    conn.close()
    return render_template("edit.html", student=student)

@app.route("/update/<int:id>", methods=["POST"])
def update_student(id):
    name = request.form["name"]
    roll = request.form["roll"]
    branch = request.form["branch"]
    marks = request.form["marks"]
    conn = get_db()
    conn.execute("UPDATE students SET name=?, roll_number=?, branch=?, marks=? WHERE id=?", 
                 (name, roll, branch, marks, id))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)