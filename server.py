import os
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder=".", static_url_path="")

try:
    from google import genai
except ImportError:
    genai = None


@app.get("/")
def home():
    return send_from_directory(".", "index.html")


@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()

    if not message:
        return jsonify({"error": "Please enter a question."}), 400

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key or genai is None:
        return (
            jsonify(
                {
                    "error": (
                        "Backend is not configured yet. Install google-genai and "
                        "set GEMINI_API_KEY before restarting server.py."
                    )
                }
            ),
            500,
        )

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=message,
        )
        reply = (response.text or "").strip() or "No response returned."
        return jsonify({"reply": reply})
    except Exception as exc:
        return jsonify({"error": f"Model request failed: {exc}"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
