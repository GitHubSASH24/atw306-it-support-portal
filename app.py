from flask import Flask

app = Flask(__name__)


@app.get("/")
def home():
    return "<h1>ATW306 IT Support Portal</h1><p>Starter application is running.</p>"