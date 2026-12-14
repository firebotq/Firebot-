from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

messages = []

HTML = """
<h1>🔥 FIRE BOT PANEL</h1>
<p>Bot is Online!</p>
<h3>Messages:</h3>
{% for m in messages %}
<p><b>{{m['from']}}:</b> {{m['text']}} -> {{m['reply']}}</p>
{% endfor %}
"""

def get_reply(text):
    t = text.lower()
    if "hi" in t or "hello" in t or "hey" in t:
        return "Hello, how are you doing and how is your day?"
    if "who are you" in t:
        return "I be Fire Bot, your smart assistant like Siri. I fit chat with you anytime!"
    if "what can you do" in t:
        return "I fit chat with you, answer your questions, and help you. Just talk to me like friend!"
    if "how are you" in t:
        return "I dey fine o! Thanks for asking. How your own day dey go?"
    if "bye" in t:
        return "Bye bye! Come back anytime, Fire Bot go dey here for you!"
    return "I hear you! Tell me more, I be Fire Bot, I dey listen."

@app.route("/")
def home():
    return render_template_string(HTML, messages=messages)

@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        return request.args.get("hub.challenge", "Fire Bot is ready")
    data = request.get_json(force=True, silent=True) or {}
    try:
        msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
        text = msg["text"]["body"]
        sender = msg["from"]
        reply = get_reply(text)
        messages.append({"from": sender, "text": text, "reply": reply})
        print(f"From {sender}: {text} -> {reply}")
    except Exception as e:
        print(e)
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
