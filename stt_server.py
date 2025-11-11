from flask import Flask, request, jsonify
import speech_recognition as sr
import base64
import io

app = Flask(__name__)
recognizer = sr.Recognizer()

@app.route("/", methods=["GET"])
def home():
    return "✅ STT Server is Running"

@app.route("/stt", methods=["POST"])
def stt():
    try:
        data = request.json["audio"]
        pcm_data = base64.b64decode(data)

        # Convert raw PCM → AudioData object
        audio = sr.AudioData(pcm_data, 16000, 2)

        text = recognizer.recognize_google(audio)
        return jsonify({"text": text})

    except Exception as e:
        return jsonify({"error": str(e)})

# ✅ Production server using waitress
from waitress import serve
import logging
import socket

# Get local IP automatically
hostname = socket.gethostname()
local_ip = socket.gethostbyname(hostname)

logging.basicConfig(level=logging.INFO)

if __name__ == "__main__":
    print("\n=========================================")
    print("✅ STT Server Started Successfully")
    print(f"🌐 Local Network URL (Wi-Fi / LAN): http://{local_ip}:5007/")
    print("💻 Same PC URL: http://127.0.0.1:5007/")
    print("📱 Use the Local URL in Unity / Android")
    print("=========================================\n")

    serve(app, host="0.0.0.0", port=5007)
