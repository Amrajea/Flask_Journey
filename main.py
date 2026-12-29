#!/bin/python3
from flask import Flask
app = Flask(__name__)
# Python Decorator, calling app and the function on flask 'route', and the Location.
@app.route("/")
def index():
    return "Why the hell I am Here ?"
app.run(host="0.0.0.0", port=5000)
