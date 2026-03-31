# Booking system prototype
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Skynest system running"

if __name__ == "__main__":
    app.run(debug=True)
