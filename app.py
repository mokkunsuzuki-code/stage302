from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

STAGE289_API_URL = os.environ.get(
    "STAGE289_API_URL",
    "https://stage289.onrender.com/verify"
)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/verify", methods=["POST"])
def verify():
    try:
        payload = request.get_json(force=True)

        response = requests.post(
            STAGE289_API_URL,
            json=payload,
            timeout=20
        )

        return jsonify({
            "proxy_stage": 302,
            "upstream": "stage289",
            "result": response.json()
        }), response.status_code

    except Exception as e:
        return jsonify({
            "proxy_stage": 302,
            "decision": "reject",
            "fail_closed": True,
            "error": str(e)
        }), 500

@app.route("/api/health")
def health():
    return jsonify({
        "ok": True,
        "stage": 302
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=3020, debug=True)
