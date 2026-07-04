from flask import Flask, request, jsonify
import ollama
from flask import send_from_directory
import os
import json

app = Flask(__name__, static_folder=".", template_folder=".")

def ask_ai(budget, days, members, style):

    prompt = f"""
You are a smart Grocery + Meal Planning AI assistant.

User details:
- Budget: ₹{budget}
- Days: {days}
- Family Members: {members}
- Country/Style Preference: {style}

IMPORTANT RULES:
- Follow food culture of {style}
- Use locally available groceries of {style} country
- Adjust nutrition according to {style} diet habits
- Scale food for {members} people
- Keep budget realistic
- Respond in less than one minute

Your tasks:

1. GROCERY LIST:
- Country-specific groceries for {style}
- Include approximate prices in local style
- Include healthy + basic items

2. MEAL PLAN:
Day-wise meals adapted to {style} cuisine
Breakfast, Lunch, Dinner

3. NUTRITION ANALYSIS:
- Per family nutrition balance
- Protein, carbs, vitamins based on {style} food habits

4. JUNK FOOD LIST:
- Country-specific junk foods for {style}
- Mention popular items

5. FINAL SUGGESTION:
- Budget sufficiency
- Health advice
- Improvement suggestions

FORMAT STRICTLY:

GROCERY LIST:
...

MEAL PLAN:
Day 1:
- Breakfast:
- Lunch:
- Dinner:

Day 2:
...

NUTRITION NOTES:
...

JUNK FOOD LIST:
...

FINAL SUGGESTION:
...
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": "You are a world-class nutrition and grocery planning assistant."},
            {"role": "user", "content": prompt}
        ],
       
    )

    return response["message"]["content"]


@app.route("/")
def home():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.route("/generate", methods=["POST"])
def generate():
    data = request.json

    result = ask_ai(
        data.get("budget"),
        data.get("days"),
        data.get("members"),
        data.get("style")
    )

    return jsonify({"response": result})


@app.route("/style.css")
def css():
    with open("style.css", "r", encoding="utf-8") as f:
        return f.read(), 200, {"Content-Type": "text/css"}

@app.route("/img/<path:filename>")
def images(filename):
    return send_from_directory("img", filename)

if __name__ == "__main__":
    app.run(debug=True)