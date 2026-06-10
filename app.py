from flask import Flask, request, jsonify, send_from_directory, session, redirect
from flask_cors import CORS
import stripe
import json
import os

app = Flask(__name__, static_folder=".")
app.secret_key = "vintscan_secret_key_2024"
CORS(app)

stripe.api_key = "TA_sk_test_51TgQXCIU9GaUakyjjvhWOscxA0gUFQ5e4SVSzjYeK5IyVg38cjgwePFrseKS1FaSIFV70TcVR7l5pba0WDrjkasK00qTOIwjIV"
STRIPE_PUBLIC_KEY = "pk_test_51TgQXCIU9GaUakyjaPIP1xqtnhfCWNyfmxshUWfw4fIQyGXxUvRadXHupn9lecnksYbwiAP0KBKHXEs4WJf6ywEB0050fXlGtW"


price_1TgShuIU9GaUakyjjfj1biRt = "price_1TgShuIU9GaUakyjjfj1biRt"
price_1TgSjJIU9GaUakyjQ8KX3wb = "price_1TgSjJIU9GaUakyjQ8KX3wb"

users = {}

def load_users():
    global users
    if os.path.exists("users.json"):
        with open("users.json", "r") as f:
            users = json.load(f)

def save_users():
    with open("users.json", "w") as f:
        json.dump(users, f)

load_users()

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/get-public-key")
def get_public_key():
    return jsonify({"key": pk_test_51TgQXCIU9GaUaky...})

@app.route("/create-subscription", methods=["POST"])
def create_subscription():
    data = request.json
    email = data.get("email")
    plan = data.get("plan")
    price_id = price_1TgShuIU9GaUakyjjfj1biRt if plan == "v1" else price_1TgSjJIU9GaUakyjQ8KX3wb
    try:
        session_stripe = stripe.checkout.Session.create(
            payment_method_types=["card"],
            mode="subscription",
            customer_email=email,
            line_items=[{"price": price_id, "quantity": 1}],
            success_url="http://localhost:5002/success?email=" + email + "&plan=" + plan,
            cancel_url="http://localhost:5002/cancel",
        )
        return jsonify({"url": session_stripe.url})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/success")
def success():
    email = request.args.get("email")
    plan = request.args.get("plan")
    if email:
        users[email] = {"plan": plan, "active": True}
        save_users()
    return send_from_directory(".", "success.html")

@app.route("/cancel")
def cancel():
    return send_from_directory(".", "index.html")

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    if email in users and users[email]["active"]:
        session["email"] = email
        session["plan"] = users[email]["plan"]
        return jsonify({"success": True, "plan": users[email]["plan"]})
    return jsonify({"success": False, "error": "Compte non trouve ou inactif"}), 401

@app.route("/check-session")
def check_session():
    if "email" in session:
        return jsonify({"logged": True, "plan": session.get("plan")})
    return jsonify({"logged": False})

@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"success": True})

if __name__ == "__main__":
    print("VintScan Site OK")
    app.run(debug=False, port=5002)