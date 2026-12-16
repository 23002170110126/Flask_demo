import os

from flask_sqlalchemy import SQLAlchemy
from flask import Flask, jsonify,session,request



app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SECRET_KEY'] = os.getenv('FLASK_SECRET_KEY')
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer,primary_key = True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    age = db.Column(db.Integer, nullable=False)

@app.route("/")
def home():
    return "Flask"

@app.route("/create-user",methods=['POST'])
def create_user():
    # user = User(
    #     name="yy",
    #     email="yy@example.com",
    #     age=25
    # )
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    age = data.get('age')
    user = User(
        name=name,
        email=email,
        age=age
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({
        "message":"user created successfully",
        "user_id": user.id 
        
    })

@app.route("/get-users",methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([{
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "age": user.age
    } for user in users])

@app.route("/get-user/<int:user_id>",methods=['GET'])
def get_user(user_id):
    user = db.get_or_404(User, user_id)
    return jsonify({
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "age": user.age
    })

@app.route("/get-user/<int:user_id>",methods=['PATCH'])
def update_user(user_id):
    data = request.get_json()
    user = db.get_or_404(User,user_id)
    if "name" in data:
        user.name = data["name"]
    if "email" in data:
        user.email = data["email"]
    if "age" in data:
        user.age = data["age"]
    db.session.commit()
    return jsonify({
        "message": "user updated successfully",
        "user":{
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "age": user.age
        }
    })
# put : complete update the user information
# patch : partially update the user information

@app.route("/users/<int:user_id>",methods=['DELETE'])
def delete_user(user_id):
    user = db.get_or_404(User, user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({
        "message": "user deletked successfully",
        "user_id": user_id
    })

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        
    app.run(debug=True)