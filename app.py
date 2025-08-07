from flask import Flask, request, jsonify
from openai import OpenAI
import os

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route("/prepare", methods=["POST"])
def prepare():
    data = request.get_json()
    role = data.get("role", "")

    prompt = f"""
    Generate 5 common interview questions for the job role: {role}.
    Also provide brief model answers for each.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # or "gpt-4.1"
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )

    text = response.choices[0].message.content
    questions = text.split("\n")  # simple split, can improve formatting

    return jsonify({"questions": questions})

if __name__ == "__main__":
    app.run(debug=True)
