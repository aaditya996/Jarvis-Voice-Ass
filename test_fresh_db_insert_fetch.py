import sqlite3
from datetime import datetime

def fresh_test():
    conn = sqlite3.connect("jarvis.db")
    cursor = conn.cursor()

    # ✅ USERS
    try:
        cursor.execute("INSERT INTO users (username, password, name, created_at) VALUES (?, ?, ?, ?)",
                       ("aaditya999", "securepass", "Aaditya Pandey", datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
    except sqlite3.IntegrityError:
        print("⚠️ Username already exists. Skipping user insert.")

    # ✅ COMMAND LOG
    cursor.execute("INSERT INTO command_log (timestamp, user_command, jarvis_response) VALUES (?, ?, ?)",
                   (datetime.now().strftime('%Y-%m-%d %H:%M:%S'), "What's the time?", "It's 12:00 PM"))

    # ✅ PERSONAL MEMORY
    cursor.execute("""
        INSERT INTO personal_memory (key, value)
        VALUES (?, ?)
        ON CONFLICT(key) DO UPDATE SET value = excluded.value
    """, ("mood", "energetic"))

    # ✅ FILE ACTIONS
    cursor.execute("INSERT INTO file_actions (action_type, target, timestamp) VALUES (?, ?, ?)",
                   ("delete", "oldfile.txt", datetime.now().strftime('%Y-%m-%d %H:%M:%S')))

    # ✅ WEATHER LOG
    cursor.execute("INSERT INTO weather_log (city, weather, temperature, timestamp) VALUES (?, ?, ?, ?)",
                   ("Dhamnod", "Cloudy", "29°C", datetime.now().strftime('%Y-%m-%d %H:%M:%S')))

    # ✅ NEWS LOG
    cursor.execute("INSERT INTO news_log (headline, source, timestamp) VALUES (?, ?, ?)",
                   ("New AI model released", "TechCrunch", datetime.now().strftime('%Y-%m-%d %H:%M:%S')))

    conn.commit()

    # 🔍 FETCH AND DISPLAY ALL DATA
    print("\n👤 USERS")
    for row in cursor.execute("SELECT * FROM users"): print(row)

    print("\n📜 COMMAND LOG")
    for row in cursor.execute("SELECT * FROM command_log"): print(row)

    print("\n🧠 PERSONAL MEMORY")
    for row in cursor.execute("SELECT * FROM personal_memory"): print(row)

    print("\n📁 FILE ACTIONS")
    for row in cursor.execute("SELECT * FROM file_actions"): print(row)

    print("\n🌦 WEATHER LOG")
    for row in cursor.execute("SELECT * FROM weather_log"): print(row)

    print("\n📰 NEWS LOG")
    for row in cursor.execute("SELECT * FROM news_log"): print(row)

    conn.close()

if __name__ == "__main__":
    fresh_test()
