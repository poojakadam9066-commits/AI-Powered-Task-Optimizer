from flask import Flask, request, jsonify
from textblob import TextBlob
import sqlite3
from datetime import datetime

app = Flask(__name__)

# DATABASE
def create_database():

    conn = sqlite3.connect('employee_moods.db')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS moods (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        employee_name TEXT,
        mood TEXT,
        score REAL,
        task TEXT,
        timestamp TEXT
    )
    ''')

    conn.commit()
    conn.close()

create_database()

# EMOTION DETECTION
def detect_emotion(text):

    analysis = TextBlob(text)

    polarity = analysis.sentiment.polarity

    if polarity > 0.3:
        mood = "Happy"

    elif polarity >= 0:
        mood = "Neutral"

    elif polarity > -0.3:
        mood = "Sad"

    else:
        mood = "Stressed"

    return mood, polarity

# TASK RECOMMENDATION
def recommend_task(mood):

    tasks = {
        "Happy": "Creative Team Work",
        "Neutral": "Normal Daily Tasks",
        "Sad": "Low Pressure Tasks",
        "Stressed": "Take Break"
    }

    return tasks.get(mood)

# API ROUTE
@app.route('/analyze', methods=['POST'])

def analyze():

    data = request.json

    employee_name = data['employee_name']

    text = data['text']

    mood, score = detect_emotion(text)

    task = recommend_task(mood)

    # SAVE DATABASE
    conn = sqlite3.connect('employee_moods.db')

    conn.execute(
        "INSERT INTO moods (employee_name, mood, score, task, timestamp) VALUES (?, ?, ?, ?, ?)",
        (employee_name, mood, score, task, str(datetime.now()))
    )

    conn.commit()
    conn.close()

    alert = "No Alert"

    if mood == "Stressed":
        alert = "Notify HR"

    return jsonify({
        "employee_name": employee_name,
        "mood": mood,
        "score": score,
        "recommended_task": task,
        "alert": alert
    })

# RUN SERVER
if __name__ == '__main__':
    app.run(debug=True)