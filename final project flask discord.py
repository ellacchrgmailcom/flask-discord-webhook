
from flask import Flask, request, jsonify, render_template
from discord_webhook import DiscordWebhook
import sqlite3
from datetime import datetime, timedelta

#עם עיברית
app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

# הגדרת הכתובת לדיסקורד (ה-URL )
my_discord_webhook_url = "https://discord.com/api/webhooks/1485589415458897920/5i09ABkM7jkCyafKebGcD2s0zQhNtMZD2l7SIu52aB3XuHZFRv9gATLlyyaeDkjgf69A"

#  חיבור לבסיס הנתונים ויצירת הטבלה )
conn = sqlite3.connect('messages.db', check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS messages (
        content TEXT, 
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
''')
conn.commit()

#  פונקציה לשליחה לדיסקורד
def send_to_discord(text):
    webhook = DiscordWebhook(url=my_discord_webhook_url, content=text)
    webhook.execute()

#  פונקציה לשמירה בבסיס הנתונים )
def save_to_database(text):
    cursor.execute('INSERT INTO messages (content) VALUES (?)', (text,))
    conn.commit()

# 1. פונקציית השליפה
def get_recent_messages():
    with sqlite3.connect('messages.db') as temp_conn:
        temp_cursor = temp_conn.cursor()

        query = "SELECT content, timestamp FROM messages WHERE timestamp > datetime('now', '-30 minutes')"
        temp_cursor.execute(query)
        return temp_cursor.fetchall()

#דפי הדפדפן
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/input_text', methods=['POST'])
def input_text():
    data = request.get_json()
    text = data.get('text')
    if text:
        send_to_discord(text)
        save_to_database(text)
        return jsonify({"status": "success", "message": "ההודעה נשלחה!"})
    return jsonify({"status": "error", "message": "אין טקסט"})


@app.route('/history')
def history():
    messages = get_recent_messages()
    return jsonify(messages)

if __name__ == "__main__":
    app.run(debug=True)
