from flask import Flask
from routes.auth import auth_routes
from routes.generate import generate_routes
from routes.user import user_routes

app = Flask(__name__)

app.register_blueprint(auth_routes)
app.register_blueprint(generate_routes)
app.register_blueprint(user_routes)

if __name__ == "__main__":
    app.run(port=5000,debug=True)