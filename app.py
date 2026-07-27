from flask import Flask, render_template, request, redirect, url_for, flash, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "lostfound123"

# ---------------- DATABASE CONNECTION ---------------- #

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="lost_found_db"
)

cursor = db.cursor(dictionary=True)

# ---------------- HOME ---------------- #

@app.route("/")
def home():
    return render_template("index.html")

# ---------------- REGISTER ---------------- #

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = request.form["password"]

        sql = """
        INSERT INTO users(name,email,phone,password)
        VALUES(%s,%s,%s,%s)
        """

        cursor.execute(sql, (name, email, phone, password))
        db.commit()

        flash("Registration Successful!")
        return redirect(url_for("login"))

    return render_template("register.html")

# ---------------- LOGIN ---------------- #

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        sql = """
        SELECT * FROM users
        WHERE email=%s AND password=%s
        """

        cursor.execute(sql, (email, password))
        user = cursor.fetchone()

        if user:

            session["user_id"] = user["id"]
            session["user_name"] = user["name"]

            flash("Login Successful!")
            return redirect(url_for("dashboard"))

        else:
            flash("Invalid Email or Password")

    return render_template("login.html")

# ---------------- DASHBOARD ---------------- #

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        name=session["user_name"]
    )

# ---------------- REPORT LOST ITEM ---------------- #

@app.route("/report_lost", methods=["GET", "POST"])
def report_lost():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        item_name = request.form["item_name"]
        category = request.form["category"]
        description = request.form["description"]
        location = request.form["location"]
        date = request.form["date"]

        sql = """
        INSERT INTO lost_items
        (user_id,item_name,category,description,location,lost_date)
        VALUES(%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(sql, (
            session["user_id"],
            item_name,
            category,
            description,
            location,
            date
        ))

        db.commit()

        flash("Lost Item Report Submitted!")
        return redirect(url_for("dashboard"))

    return render_template("report_lost.html")

# ---------------- REPORT FOUND ITEM ---------------- #

@app.route("/report_found", methods=["GET", "POST"])
def report_found():

    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        item_name = request.form["item_name"]
        category = request.form["category"]
        description = request.form["description"]
        location = request.form["location"]
        date = request.form["date"]

        sql = """
        INSERT INTO found_items
        (user_id,item_name,category,description,location,found_date)
        VALUES(%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(sql, (
            session["user_id"],
            item_name,
            category,
            description,
            location,
            date
        ))

        db.commit()

        flash("Found Item Report Submitted!")
        return redirect(url_for("dashboard"))

    return render_template("report_found.html")

# ---------------- VIEW LOST ITEMS ---------------- #

@app.route("/lost_items")
def lost_items():

    cursor.execute("SELECT * FROM lost_items ORDER BY id DESC")
    items = cursor.fetchall()

    return render_template(
        "lost_items.html",
        items=items
    )

# ---------------- VIEW FOUND ITEMS ---------------- #

@app.route("/found_items")
def found_items():

    cursor.execute("SELECT * FROM found_items ORDER BY id DESC")
    items = cursor.fetchall()

    return render_template(
        "found_items.html",
        items=items
    )

# ---------------- LOGOUT ---------------- #

@app.route("/logout")
def logout():

    session.clear()
    flash("Logged Out Successfully!")
    return redirect(url_for("login"))

# ---------------- RUN ---------------- #

if __name__ == "__main__":
    app.run(debug=True)