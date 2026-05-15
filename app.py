from flask import Flask, jsonify, request
from weather import get_weather

app = Flask(__name__)


@app.route("/")
# AUTONOMOUS FIX APPLIED
def home():
    return "Buggy Weather API Running"


@app.route("/weather", methods=["GET"])
def weather():

    city = request.args.get("city")

    # BUG 2
    # typo in function variable

    temprature = get_weather(city)

    return jsonify({
        "city": city,
        "temperature": temperature
    })


if __name__ == "__main__":
    app.run(debug=True)
