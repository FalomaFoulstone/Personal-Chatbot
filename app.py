import os
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Pull the API key securely from environment variables instead of hardcoding it
API_KEY = os.environ.get("GEMINI_API_KEY")
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent?key={API_KEY}"

history = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat():
    user_message = request.get_json().get("message", "")
    history.append({"role": "user", "parts": [{"text": user_message}]})
    
    try:
        response = requests.post(URL, headers={'Content-Type': 'application/json'}, json={"contents": history})
        response.raise_for_status()
        bot_text = response.json()['candidates'][0]['content']['parts'][0]['text']
        history.append({"role": "model", "parts": [{"text": bot_text}]})
        return jsonify({"response": bot_text})
    except Exception as e:
        print(e)
        if history: history.pop()
        return jsonify({"response": "I am having trouble connecting to the brain right now."})

if __name__ == "__main__":
    app.run(debug=True)