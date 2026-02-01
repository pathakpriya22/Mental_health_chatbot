import pyttsx3

from flask import Flask, render_template, request, session

app = Flask(__name__)
engine = pyttsx3.init()
engine.setProperty('rate', 160)  # speaking speed

app.secret_key = "mental_health_secret"  # required for session

@app.route("/", methods=["GET", "POST"])
def home():
    reply = ""

    # If name not saved yet
    if "username" not in session:
        if request.method == "POST":
            session["username"] = request.form["username"]
            reply = f"Welcome {session['username']} 💙 You can now share anything with me."
        return render_template("index.html", ask_name=True, reply=reply)

    # Name already saved
    if request.method == "POST":
        message = request.form["message"]
        msg = message.lower()
        username = session["username"]

        if any(word in msg for word in ["sad", "depressed", "cry", "low"]):
            reply = f"{username}, I’m really sorry you’re feeling this way 💙. You’re not alone."

        elif any(word in msg for word in ["stress", "pressure", "overwhelmed"]):
            reply = f"{username}, it sounds heavy 😔. Let’s take things one step at a time."

        elif any(word in msg for word in ["anxious", "panic", "scared"]):
            reply = f"{username}, anxiety can be hard 😰. Take a slow breath with me."

        elif any(word in msg for word in ["happy", "good", "excited"]):
            reply = f"I’m glad to hear that, {username}! 😊"

        else:
            reply = f"{username}, I’m listening 🤍. Tell me more."

    return render_template("index.html", ask_name=False, reply=reply)

if __name__ == "__main__":
    app.run(debug=True)
def speak(text):
    engine.say(text)
    engine.runAndWait()
