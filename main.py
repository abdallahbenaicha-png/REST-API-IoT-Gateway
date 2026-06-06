from flask import Flask, jsonify
import random

app = Flask(__name__)

@app.route('/sensor', methods=['GET'])
def sensor_data():
    data = {
        "temperature": round(random.uniform(25, 85), 2),
        "vibration": round(random.uniform(0.1, 4.5), 2),
        "status": "OK"
    }
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
