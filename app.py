from flask import Flask, render_template, request
import sqlite3
import pickle
from datetime import datetime

app = Flask(__name__)

# Load trained model
with open("model.pkl", "rb") as f:
    model, vectorizer = pickle.load(f)

# Database setup
def init_db():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS scans(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email_text TEXT,
        prediction TEXT,
        confidence REAL,
        scan_date TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    email_text = request.form["email"]

    transformed = vectorizer.transform([email_text])

    prediction = model.predict(transformed)[0]

    confidence = max(model.predict_proba(transformed)[0]) * 100

    result = "Phishing" if prediction == 1 else "Safe"

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO scans(email_text,prediction,confidence,scan_date)
    VALUES(?,?,?,?)
    """,
    (
        email_text,
        result,
        round(confidence,2),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

    return render_template(
        "result.html",
        prediction=result,
        confidence=round(confidence,2)
    )


if __name__ == "__main__":
    app.run(debug=True)