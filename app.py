from flask import Flask, redirect, request, render_template, session, url_for,flash, session
from uuid import UUID
import os
from dotenv import load_dotenv
load_dotenv()
# uuid : unique name identifier for resources

app =Flask(__name__)

app.secret_key = os.environ.get("FLASK_SECRET_KEY", )


@app.route("/login")
def login():
    session['username'] = "MyUser"
    return "Login successful"


@app.route("/dashboard")
def dashboard():
    username = session.get('username')
    if not username:
        return "Please login first "
    return f"Welcome to the dashboard, {username}"

@app.route("/logout")
def logout():
    username = session.pop("username",None)
    if not username:
        return "No user was logged in"
    return "Logout successful"
@app.route('/')
def hello():
    app_name = os.environ.get("FLASK_APP_NAME", "My Flask App")
    return f"Hello, from {app_name}"

@app.route('/about')
def about():
    return "About page  "

@app.route("/users")
def users():
    return "Users page"

# one dynamic route example
@app.route("/user/<name>")
def user(name):
    return f"User page for {name}"

# Integer dynamic route example
@app.route("/user/<int:id>")
def user_by_id(id):
    return f"User page for ID {id}"

# dynamic route example with multiple parameters
@app.route("/student/<name>/<course>")
def student(name,course):
    return f"Student page for {name} enrolled in {course}"

# Float dynamic route example
@app.route("/price/<float:score>")
def price(score):
    return f"price page for score {score}"


# Path dynamic route example
@app.route("/url/<path:file_path>")
def file_path(file_path):
    return f"File path is {file_path}"

@app.route("/uuid/<uuid:uid>")
def uuid_route(uid):
    return f"UUID page for {uid}"

# handle query parameters
@app.route("/search")
def search():
    # Get the 'name' query parameter from the URL, default to "Guest" if not provided
    name = request.args.get("name","Guest")
    course = request.args.get("course","Unknown")
    return f"{name} is learning {course}"

@app.route("/html")
def html():
    name = "Ram"
    courses = ["AI","Python","Java","Html"]
    city ="ah"
    first_name = "Ram"
    last_name = "Sharma"
    is_login_in =False
    marks = 75

    student = {
        "name": name,
        "courses": courses,
        "city": city,
        "first_name": first_name,
        "last_name": last_name,
        "is_login_in": is_login_in,
        "marks": marks
    }
    return render_template("index.html",name=name, courses=courses, city=city, first_name=first_name, last_name=last_name, is_login_in=is_login_in, marks=marks,student = student )

@app.route("/html2")
def html2():
    return render_template("index2.html")

@app.route("/about2")
def about_html():
    
    return render_template("about.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    username = ""
    email = ""
    message = ""
    age=0
    if request.method == "POST":
        username= request.form.get("username","").strip()
        email = request.form.get("email","").strip()
        message = request.form.get("message","").strip()
        age= request.form.get("age","").strip()
        # return f"Received message from {username} ({email}): {message}"

        if not username or not email or not message or not age:
            return "All fields are required"

        if not age.isdigit():
            return "Age must be a number"
        age = int(age)
        flash("Registration successful !")
        # return redirect(url_for("success"))
    
    return render_template("contact.html",name=username,email=email,message=message,age=age)

@app.route("/success")
def success():
    return "Form submitted successfully"

@app.route("/searching")
def searching():
    query = request.args.get("query","")
    return f"Search results for query: {query}"


if __name__ == '__main__':
    app.run(debug=True)

    # debug mode enables auto refresh automatically on code changes 
    
