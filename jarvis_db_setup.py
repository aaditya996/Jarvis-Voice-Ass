import sqlite3

def create_jarvis_tables():
    conn = sqlite3.connect("jarvis.db")
    cursor = conn.cursor()

    # 1. Users table (for authentication)
    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        name TEXT,
        created_at TEXT
    )''')

    # 2. Command history table
    cursor.execute('''CREATE TABLE IF NOT EXISTS command_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        user_command TEXT,
        jarvis_response TEXT
    )''')

    # 3. Personal memory (name, mood, etc.)
    cursor.execute('''CREATE TABLE IF NOT EXISTS personal_memory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        key TEXT UNIQUE,
        value TEXT
    )''')

    # 4. File activity table
    cursor.execute('''CREATE TABLE IF NOT EXISTS file_actions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        action_type TEXT,
        target TEXT,
        timestamp TEXT
    )''')

    # 5. Weather API log
    cursor.execute('''CREATE TABLE IF NOT EXISTS weather_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        city TEXT,
        weather TEXT,
        temperature TEXT,
        timestamp TEXT
    )''')

    # 6. News log table
    cursor.execute('''CREATE TABLE IF NOT EXISTS news_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        headline TEXT,
        source TEXT,
        timestamp TEXT
    )''')

    conn.commit()
    conn.close()
    print("✅ All tables created successfully in jarvis.db")

if __name__ == "__main__":
    create_jarvis_tables()
