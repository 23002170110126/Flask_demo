from flask import Flask, request, render_template
from uuid import UUID
# uuid : unique name identifier for resources

app =Flask(__name__)

@app.route('/')
def hello():
    return "Hello, from Flask"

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



if __name__ == '__main__':
    app.run(debug=True)

    # debug mode enables auto refresh automatically on code changes 
    
