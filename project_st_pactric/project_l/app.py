from flask import Flask, render_template, request, redirect, url_for,session
# from werkzeug.security import check_password_hash
import sqlite3


app = Flask(__name__)
app.secret_key = "your_secret_key" 

def get_db_connection():
    conn = sqlite3.connect("data.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def login_valdation():
    return render_template("login.html")


@app.route("/home")
def home():
    return render_template("index.html")
# @app.route("/")
# def home():
#     return render_template("index.html")



# ----- LOGIN PAGE -----
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        gname = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()
        user = conn.execute("SELECT * FROM user WHERE email=? AND password=?",
                            (gname,password,)).fetchone()
        conn.close()
        
        if user :
            return redirect(url_for("home"))
        else:
            return render_template("login.html", error="Invalid credentials")

        # if user and check_password_hash(user["password"], password):
        #     session["user"] = gname
        #     return redirect(url_for("home"))
        # else:
        #     return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")

#  Register page
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        # Simple validation
        if not name or not email or not password:
            return "Please fill all fields"

        # Insert into database
        conn = get_db_connection()
        conn.execute(
            "INSERT INTO user (name, email, password) VALUES (?, ?, ?)",
            (name, email, password)
        )
        conn.commit()
        conn.close()

        return redirect(url_for("home"))

    return render_template("register.html")

       
# ----- STATES PAGE -----
@app.route("/states")
def states():
    return render_template("states.html")


if __name__ == "__main__":
    app.run(debug=True)
