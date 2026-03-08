from flask import Blueprint, request, jsonify
from controllers.auth_controller import register_user

auth_routes = Blueprint("auth",__name__)

@auth_routes.route("/register",methods=["POST"])
def register():

    data = request.json

    username = data["username"]
    email = data["email"]
    password = data["password"]

    result = register_user(username,email,password)

    return jsonify(result)