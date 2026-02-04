from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "DevOps Platform Running"

@app.route("/health")
def health():
    return {"status": "OK"}

app.run(host="0.0.0.0", port=5000)

