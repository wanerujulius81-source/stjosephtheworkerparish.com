from flask import Flask, jsonify, request
import mysql.connector
from flask_cors import CORS
from config import DB_CONFIG

app = Flask(__name__)
CORS(app)  # allow frontend JS to access the API

# Connect to MySQL
def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/')
def home():
    return jsonify({"message": "St. Joseph Parish Backend API Active"})

# --- EVENTS ENDPOINTS ---
@app.route('/api/events', methods=['GET'])
def get_events():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM events ORDER BY event_date ASC")
    events = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(events)

@app.route('/api/events', methods=['POST'])
def add_event():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO events (title, event_date, description) VALUES (%s, %s, %s)",
        (data['title'], data['event_date'], data['description'])
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Event added successfully"})

# --- DONATIONS ENDPOINTS ---
@app.route('/api/donate', methods=['POST'])
def add_donation():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO donations (name, email, amount, purpose) VALUES (%s, %s, %s, %s)",
        (data['name'], data['email'], data['amount'], data['purpose'])
    )
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": "Donation recorded successfully"})

@app.route('/api/donations', methods=['GET'])
def get_donations():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM donations ORDER BY created_at DESC")
    donations = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(donations)

if __name__ == '__main__':
    app.run(debug=True)
