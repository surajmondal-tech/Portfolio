from flask import Flask, render_template, send_from_directory, request, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/assets/<path:filename>")
def assets(filename):
    return send_from_directory("assets", filename)

@app.route("/api/contact", methods=["POST"])
def contact():
    data = request.get_json() or request.form
    name = data.get("name")
    email = data.get("email")
    message = data.get("message")

    if not name or not email or not message:
        return jsonify({"success": False, "error": "All fields are required."}), 400

    # Process or log contact submission
    print(f"Contact received from {name} ({email}): {message}")
    return jsonify({"success": True, "message": "Thank you! Your message has been sent successfully."})

if __name__ == "__main__":
    app.run(debug=True, port=5000)

