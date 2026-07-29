from flask import Flask, render_template

from app.routes.users_routes import users_bp
from app.routes.api_users_routes import api_users_bp
from app.routes.frontend_routes import frontend_bp


app = Flask(
    __name__,
    template_folder="app/templates"
)


app.register_blueprint(
    users_bp
)

app.register_blueprint(
    api_users_bp
)

app.register_blueprint(
    frontend_bp
)

@app.route("/")
def home():
    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)