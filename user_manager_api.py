from flask import Flask, request, jsonify
from user_manager import UserManager

app = Flask(__name__)
manager = UserManager()

@app.before_request
def add_users():
    if not manager.read_users():
        manager.create_users("Martyna", 30)
        manager.create_users("Szymon", 23)
        manager.create_users("Martyna", 25)
        manager.create_users("Rafal", 24)
        manager.create_users("Martyna", 21)
        manager.create_users("Olaf", 28)


# POST
@app.route("/users", methods=["POST"])
def create_user():
    data = request.json
    name = data.get("name")
    age = data.get("age")

    if not name or not age:
        return jsonify({"error": "name or age are nonexistent"})

    user = manager.create_users(name, age)
    return jsonify(user)


# GET - READ ALL USERS
@app.route("/users", methods=["GET"])
def read_users():
    users = manager.read_users()
    return jsonify(users)


# GET - READ ONE USER
@app.route("/users/<int:user_id>", methods=["GET"])
def read_user_by_id(user_id):
    user = manager.find_user_by_id(user_id)
    if user:
        return jsonify(user)
    else:
        return jsonify({"error": "User not found!"})


# PUT - UPDATE
@app.route("/users/<int:user_id>", methods=["PUT", "PATCH"])
def update_user_by_id(user_id):
    data = request.json
    new_name = data.get("name")
    new_age = data.get("age")
    user = manager.update_users(user_id, new_name, new_age)

    if user:
        return jsonify(user)
    return jsonify({"error": "User not found!"})


# DELETE - DELETE by ID
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user_by_id(user_id):
    if manager.delete_users_by_id(user_id):
        return jsonify({"message": "User has been deleted"})
    else:
        return jsonify({"error": "User not found"})


# DELETE - DELETE by name
@app.route("/users", methods=["DELETE"])
def delete_users_by_name():
    data=request.json
    name = data.get("name")
    manager.delete_users_by_name(name)
    return jsonify({"message": f"Users with name {name} have been deleted"})


@app.route("/", methods=["GET"])
def home_page():
    return jsonify({
        "message":"Welcome to the User Manager API",
        "endpoints": {
            "POST /users": "Create a new user",
            "GET /users": "Get all the users",
            "GET /users/<id>": "Get a single user by ID",
            "PUT/PATCH /users/<id>": "Update the user",
            "DELETE /users/<id>": "Delete a user by ID",
            "DELETE /users": "Delete users by name"
        }
    })


if __name__ == "__main__":
    app.run(debug=True)