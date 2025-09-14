import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

API_TOKEN = os.getenv("API_TOKEN")

@app.route("/", methods=["GET"])
def home():
    return {"status": "Battery Logs API is running 🚀"}

@app.route("/getBatteryData", methods=["POST"])
def get_battery_data():
    try:
        data = request.json
        buid = data.get("buid")

        if not buid:
            return jsonify({"error": "Missing 'buid' in request"}), 400

        response = requests.post(
            "https://bss-webadmin-api.lectrixev.com/batteriesMaster/batteryMappingLogs",
            headers={
                "Accept": "application/json, text/plain, */*",
                "Content-Type": "application/json",
                "Authorization": f"Bearer {API_TOKEN}"
            },
            json={"buid": buid, "page": 1, "pageSize": 100}
        )

        return jsonify(response.json())

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
