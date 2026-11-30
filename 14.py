from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return {"message": "API is working"}

@app.route("/hello")
def hello():
    return {"message": "Hello BCA"}

@app.route("/students")
def students():
    return [
        {"id": 1, "name": "Rahul"},
        {"id": 2, "name": "Priya"}
    ]

if __name__ == "__main__":
    app.run(debug=True)