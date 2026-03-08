from flask import Blueprint, request, jsonify
from controllers.image_controller import generate

generate_routes = Blueprint("generate",__name__)

@generate_routes.route("/generate",methods=["POST"])
def generate_image_route():

    data = request.json

    prompt = data["prompt"]
    user_id = data["user_id"]

    filename = generate(prompt,user_id)

    return jsonify({
        "image": filename
    })