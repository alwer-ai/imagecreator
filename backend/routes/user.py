from flask import Blueprint, jsonify
from config.database import get_connection

user_routes = Blueprint("user",__name__)

@user_routes.route("/users")
def get_users():

    conn = get_connection()

    users = conn.execute("SELECT * FROM users").fetchall()

    return jsonify([dict(x) for x in users])