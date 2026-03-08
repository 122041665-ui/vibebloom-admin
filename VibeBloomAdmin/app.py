from flask import Flask, render_template
from blueprints.admin import admin_bp

app = Flask(__name__)
app.register_blueprint(admin_bp)


@app.route("/")
def home():
    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)