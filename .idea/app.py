from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# DB setup
conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS team (
    name TEXT
)
""")
conn.commit()

players = [
    "Virat Kohli", "Rohit Sharma",
    "MS Dhoni", "Hardik Pandya",
    "Jasprit Bumrah", "KL Rahul"
]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/create", methods=["GET", "POST"])
def create_team():
    if request.method == "POST":
        selected = request.form.getlist("player")

        cursor.execute("DELETE FROM team")

        for p in selected:
            cursor.execute("INSERT INTO team VALUES (?)", (p,))

        conn.commit()
        return redirect("/view")

    return render_template("create_team.html", players=players)

@app.route("/view")
def view_team():
    cursor.execute("SELECT * FROM team")
    data = cursor.fetchall()
    return render_template("view_team.html", team=data)

if __name__ == "__main__":
    app.run(debug=True)