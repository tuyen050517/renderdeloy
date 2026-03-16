from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from config import Config

app = Flask(__name__)

app.secret_key = "secret123"

app.config.from_object(Config)
print("DATABASE:", app.config["SQLALCHEMY_DATABASE_URI"])
db = SQLAlchemy(app)

# =====================
# DATABASE MODEL
# =====================

class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100))

    email = db.Column(db.String(100), unique=True)

    password = db.Column(db.String(100))


# =====================
# ROUTES
# =====================

@app.route("/")
def register_page():

    return render_template("register.html")


@app.route("/register", methods=["POST"])
def register():

    username = request.form["username"]

    email = request.form["email"]

    password = request.form["password"]

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return "Email already exists"

    user = User(username=username, email=email, password=password)

    db.session.add(user)

    db.session.commit()

    return redirect("/login")


@app.route("/login")
def login_page():

    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():

    email = request.form["email"]

    password = request.form["password"]

    user = User.query.filter_by(email=email, password=password).first()

    if user:

        session["user"] = user.username

        return redirect("/home")

    return "Login failed"


@app.route("/home")
def home():

    if "user" not in session:

        return redirect("/login")

    return render_template("home.html", username=session["user"])


@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/login")


# =====================

if __name__ == "__main__":

    with app.app_context():

        db.create_all()

    app.run(debug=True)
   