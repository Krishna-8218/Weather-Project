from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

API_KEY = "0b614a051a908445954092b07db9c2ca"   # put your real key here

@app.route('/')
def home():
    return "Weather Backend is Running!"


@app.route('/weather')
def get_weather():
    city = request.args.get('city')
    unit = request.args.get('unit', 'metric')  # default metric if not provided

    if not city:
        return jsonify({"error": "Please provide a city name"}), 400

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units={unit}"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        return jsonify({"error": "City not found"}), 404
    
    return jsonify({
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "description": data["weather"][0]["description"],
        "humidity": data["main"]["humidity"],
        "icon": data["weather"][0]["icon"],  # ⭐ make sure this is included
        "unit": "°C" if unit == "metric" else "°F"
})



if __name__ == "__main__":
    app.run(debug=True)
