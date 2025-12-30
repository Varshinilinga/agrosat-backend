from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "AgroSat AI Backend is running"})

@app.route("/analyze", methods=["POST"])
def analyze():
    return jsonify({
        "NDVI": 0.72,
        "NDWI": 0.41,
        "SAVI": 0.63,
        "Crop_Status": "Healthy"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
