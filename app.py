import os
from flask import Flask, jsonify

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "1.0.0")
BUILD = os.getenv("BUILD_NUMBER", "local")
COMMIT = os.getenv("GIT_COMMIT", "none")


@app.route("/")
def home():
    return jsonify(
        message="Hello from Jenkins demo app!",
        version=VERSION,
        build=BUILD,
        commit=COMMIT[:7],
    )


@app.route("/health")
def health():
    return jsonify(status="ok", version=VERSION)


@app.route("/add/<int:a>/<int:b>")
def add(a, b):
    return jsonify(result=a + b)


@app.route("/multiply/<int:a>/<int:b>")
def multiply(a, b):
    return jsonify(result=a * b)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)