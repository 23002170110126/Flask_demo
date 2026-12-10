from flask import Flask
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

# dynamic route example with multiple parameters
@app.route("/student/<name>/<course>")
def student(name,course):
    return f"Student page for {name} enrolled in {course}"

if __name__ == '__main__':
    app.run(debug=True)

    # debug mode enables auto refresh automatically on code changes 