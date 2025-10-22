from flask import Flask, jsonify

app = Flask(__name__)

def get_weather_from_api(city):
    # Simulated external API call
    pass

@app.route('/weather/<city>')
def weather(city):
    temperature = get_weather_from_api(city)
    return jsonify({"city": city, "temperature": temperature})
