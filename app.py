from flask import Flask, render_template, request, jsonify
from ai_risk import predict_risk
from blockchain import store_evidence

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    risk = predict_risk(data["location"], data["time"])
    return jsonify({"risk_level": risk})

@app.route("/sos", methods=["POST"])
def sos():
    data = request.json
    block = store_evidence(data)
    return jsonify({"status": "SOS Sent", "block_hash": block})

if __name__ == "__main__":
    app.run(debug=True)