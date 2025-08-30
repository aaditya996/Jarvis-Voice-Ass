import sqlite3
from datetime import datetime
import pyttsx3
import webbrowser
from assistant.file_operations import create_folder, delete_folder, create_file, delete_file
from assistant.system_control import open_bluetooth_settings, toggle_wifi, volume_control, system_control, set_brightness
import re
import os
import requests
import random
# import pyjokes
import wikipedia
import psutil
import pyautogui
import threading
import platform
import shutil
from googleapiclient.discovery import build

# Google API Config
GOOGLE_API_KEY = "AIzaSyCLwYDxPEh-1nlaT5MLuVLDfcscwGsAy9Y"
SEARCH_ENGINE_ID = "32de7814bd43f45bc"

def google_search(query, num_results=3):
    service = build("customsearch", "v1", developerKey=GOOGLE_API_KEY)
    result = service.cse().list(q=query, cx=SEARCH_ENGINE_ID, num=num_results).execute()
    if "items" in result:
        return [item["snippet"] for item in result["items"]]
    else:
        return ["Sorry, I couldn't find anything on Google."]
# Initialize the engine
engine = pyttsx3.init()

def speak(text):
    try:
        engine.say(text)
        engine.runAndWait()
    except RuntimeError:
        pass  # Skip if already running

# ---- Database Setup ----
def init_db():
    conn = sqlite3.connect("jarvis.db")
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS command_log (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        timestamp TEXT,
                        user_command TEXT,
                        jarvis_response TEXT
                    )''')
    conn.commit()
    conn.close()

def save_to_db(command, response):
    conn = sqlite3.connect("jarvis.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO command_log (timestamp, user_command, jarvis_response) VALUES (?, ?, ?)",
                   (datetime.now().strftime('%Y-%m-%d %H:%M:%S'), command, response))
    conn.commit()
    conn.close()
# Password check function
def verify_password():
    correct_password = "2580"   # yaha apna strong password daalna
    speak("Please enter the password")
    user_pass = input("Enter password: ")   # CLI input (secure version me getpass use kar sakte ho)
    
    if user_pass == correct_password:
        return True
    else:
        speak("Incorrect password. Access denied.")
        return False

def get_weather(city):
    api_key = "1afe9d0f9fcf43eb23a01efd716a7123"  # Replace with your actual key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        if response.status_code != 200:
            speak("Sorry, I couldn't get the weather right now.")
            print("Weather API Error:", response.status_code, response.text)
            return "Failed to fetch weather."

        data = response.json()

        if data.get("cod") != 200:
            speak("Sorry, I couldn't find the weather for that location.")
            print("City not found:", data)
            return "City not found."

        weather = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        humidity = data["main"].get("humidity")
        wind_speed = data["wind"].get("speed")

        weather_report = (
            f"The weather in {city} is {weather} with a temperature of {temp}°C, "
            f"humidity of {humidity}% and wind speed of {wind_speed} meters per second."
        )

        speak(weather_report)
        return weather_report

    except Exception as e:
        speak("An error occurred while fetching the weather.")
        print("Exception in get_weather:", str(e))
        return f"Error: {str(e)}"


# def get_news(country="in", category=None):
#     api_key = "e58b9e29e747448baf67f6949942d24e"  #  Your key
#     base_url = "https://newsapi.org/v2/top-headlines?"

#     params = {
#         "apiKey": api_key,
#         "country": country.lower()
#     }

#     if category:
#         params["category"] = category.lower()

#     try:
#         response = requests.get(base_url, params=params)
#         print("News API Status:", response.status_code)

#         if response.status_code != 200:
#             speak("News laane mein dikkat ho gayi hai.")
#             print("Error response:", response.text)
#             return "❌ News fetch failed."

#         news_data = response.json()
#         print("News JSON:", news_data)

#         articles = news_data.get("articles", [])[:5]

#         if not articles:
#             speak("Filhal koi news available nahi hai.")
#             return "No news available at the moment."

#         speak("Yeh rahi top news headlines:")
#         for i, article in enumerate(articles):
#             title = article.get('title', 'No title')
#             print(f"{i+1}. {title}")
#             speak(f"{i+1}. {title}")

#         return "✅ News fetched successfully."

#     except Exception as e:
#         speak("News fetch karte waqt kuch error aayi.")
#         print("Exception:", str(e))
#         return f"❌ Error: {str(e)}"

# Initialize database when script runs
init_db()

# Accepts text input (not mic)
def run_jarvis_text(command):
    command = command.lower()
    response = ""

    if "time" in command:
        current_time = datetime.now().strftime('%I:%M %p')
        speak(f"The time is {current_time}")
        response = f"The time is {current_time}"


    elif "date" in command or "today" in command or "what is the date" in command:
        today = datetime.now().strftime('%A, %d %B %Y')
        speak("Today's date is")
        speak(today)
        response = f"Today is {today}"

    elif "hi jarvis" in command or "hello jarvis" in command:
        responses = [
            "Hello Sir, what may I help you ?",
            "Hi Sir, Jarvis at your service.",
            "Hello Aaditya Sir, what can I do for you?",
            "Hi Sir, nice to hear from you."
        ]
        response = random.choice(responses)
        speak(response)


    elif "open youtube" in command:
        speak("Opening YouTube now.")
        webbrowser.open("https://youtube.com")
        response = "Opening YouTube"

    elif "open google" in command:
        speak("Opening Google.")
        webbrowser.open("https://google.com")
        response = "Opening Google"

    elif "open chrome" in command:
        speak("Opening Chrome.")
        path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
        os.startfile(path)
        response = "Opening Chrome"

    elif "open notepad" in command:
        speak("Opening Notepad.")
        os.system("notepad")
        response = "Opening Notepad"

    elif "open word" in command:
        speak("Opening Microsoft Word.")
        path = "C:\\Program Files\\Microsoft Office\\root\\Office16\\WINWORD.EXE"
        os.startfile(path)
        response = "Opening Microsoft Word"

    elif "open file explorer" in command:
        speak("Opening File Explorer.")
        os.system("explorer")
        response = "Opening File Explorer"
    
    elif "open whatsapp" in command:
        speak("Opening WhatsApp.")
        os.system('start shell:AppsFolder\\5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App')
        response = "Opening WhatsApp"

    elif "open instagram" in command:
        speak("Opening Instagram in browser.")
        webbrowser.open("https://www.instagram.com")
        response = "Opening Instagram"


    elif "play music" in command:
        speak("Playing music from your Relief folder.")
        music_dir = "E:\\Relief"
        try:
            songs = os.listdir(music_dir)
            os.startfile(os.path.join(music_dir, songs[0]))
            response = "Playing music"
        except:
            response = "No music found or path is invalid."
            speak(response)

    elif "system information" in command or "system info" in command or "configuration" in command:
        speak("Let me check your system configuration.")
        cpu = psutil.cpu_percent()
        ram = round(psutil.virtual_memory().total / (1024**3), 2)
        used_ram = psutil.virtual_memory().percent
        disk = round(shutil.disk_usage("/").total / (1024**3), 2)
        battery = psutil.sensors_battery()
        os_name = platform.system()
        os_version = platform.version()
        processor = platform.processor()

        speak(f"Operating System: {os_name}, version {os_version}")
        speak(f"Processor: {processor}")
        speak(f"CPU usage is {cpu} percent")
        speak(f"RAM usage is {used_ram} percent out of {ram} gigabytes")
        speak(f"Total disk size is {disk} gigabytes")
        speak(f"Battery is at {battery.percent} percent")

        response = (f"OS: {os_name}, Version: {os_version}. "
                    f"Processor: {processor}. CPU Usage: {cpu}%. "
                    f"Total RAM: {ram} GB, Used: {used_ram}%. "
                    f"Disk: {disk} GB. "
                    f"Battery: {battery.percent}%")

    elif "screenshot" in command:
        speak("Taking screenshot now.")
        screenshot = pyautogui.screenshot()
        screenshot.save("screenshot.png")
        response = "Screenshot taken and saved"
        speak(response)

    elif "open excel" in command:
        speak("Opening Microsoft Excel.")
        path = "C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE"
        os.startfile(path)
        response = "Opening Microsoft Excel"

    elif "open powerpoint" in command:
        speak("Opening Microsoft PowerPoint.")
        path = "C:\\Program Files\\Microsoft Office\\root\\Office16\\POWERPNT.EXE"
        os.startfile(path)
        response = "Opening PowerPoint"

    elif "open calendar" in command:
        speak("Opening Windows Calendar.")
        os.system("start outlookcal:")
        response = "Opening Calendar"

    elif "open calculator" in command:
        speak("Opening Calculator.")
        os.system("start calc")
        response = "Opening Calculator"
    
    elif "open clock" in command:
        speak("Opening Clock.")
        os.system("start ms-clock:")
        response = "Opening Clock"

    elif "open command prompt" in command or "open cmd" in command:
        speak("Opening Command Prompt.")
        os.system("start cmd")
        response = "Opening Command Prompt"

    elif "open settings" in command:
        speak("Opening Settings.")
        os.system("start ms-settings:")
        response = "Opening Settings"

    elif "open microsoft edge" in command or "open edge" in command:
        speak("Opening Microsoft Edge.")
        os.system("start msedge")
        response = "Opening Microsoft Edge"

    elif "open idle" in command or "open python idle" in command:
        speak("Opening Python IDLE.")
        path = "C:\\Users\\Aadi0\\AppData\\Local\\Programs\\Python\\Python37\\Lib\\idlelib\\idle.pyw"
        os.startfile(path)
        response = "Opening Python IDLE"

    elif "open vs code" in command or "open visual studio code" in command:
        speak("Opening Visual Studio Code.")
        path = "C:\\Users\\Aadi0\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
        os.startfile(path)
        response = "Opening Visual Studio Code"



    elif "joke" in command:
        jokes = [
            "Teacher: Why are you late? Student: Because of the sign on the road. Teacher: What sign? Student: It said, 'School Ahead, Go Slow!'",
            "Why don’t scientists trust atoms? Because they make up everything!",
            "Why did the computer go to the doctor? Because it had a virus!",
            "Dad: I’m reading a book on anti-gravity. It’s impossible to put down!",
            "Why don't eggs tell jokes? They'd crack each other up."
        ]
        response = random.choice(jokes)
        speak("Here’s a real joke for you.")
        speak(response)


    elif "search" in command:
        search_query = command.replace("search", "").strip()
        speak(f"Searching Google for {search_query}")
        webbrowser.open(f"https://www.google.com/search?q={search_query}")
        response = f"Searching Google for {search_query}"

    elif "youtube search" in command:
        search_query = command.replace("youtube search", "").strip()
        speak(f"Searching YouTube for {search_query}")
        webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}")
        response = f"Searching YouTube for {search_query}"

    # elif "who is" in command or "what is" in command:
    #     speak("Let me look that up for you.")
    #     try:
    #         result = wikipedia.summary(command, sentences=2)
    #         speak("Here’s what I found.")
    #         speak(result)
    #         response = result
    #     except:
    #         response = "Sorry, I couldn't find that on Wikipedia."
    #         speak(response)
    elif "who is" in command or "what is" in command or "latest" in command or "news" in command or "top" in command:
        speak("Let me look that up for you.")
        try:
            # Pehle Google try karega
            google_results = google_search(command)
            if google_results and google_results[0] != "Sorry, I couldn't find anything on Google.":
                response = google_results[0]
                speak("Here’s what I found on Google.")
                speak(response)
            else:
                raise Exception("No Google result found")
        except:
            # Agar Google fail ho jaye to Wikipedia fallback
            try:
                result = wikipedia.summary(command, sentences=2)
                speak("Here’s what I found on Wikipedia.")
                speak(result)
                response = result
            except:
                response = "Sorry, I couldn't find that on Google or Wikipedia."
                speak(response)




    elif "your name" in command:
        response = "I am Jarvis, your voice assistant."
        speak(response)
    
    # elif "news" in command or "headlines" in command:
    # # 🟢 Step 1: Set default values FIRST
    #     country = "in"
    #     category = None

    #     # 🟡 Step 2: Check for country in command
    #     if "us" in command:
    #         country = "us"
    #     elif "uk" in command:
    #         country = "gb"
    #     elif "india" in command or "bharat" in command:
    #         country = "in"

    #     # 🔵 Step 3: Check for category in command
    #     if "business" in command:
    #         category = "business"
    #     elif "technology" in command:
    #         category = "technology"
    #     elif "sports" in command:
    #         category = "sports"
    #     elif "entertainment" in command:
    #         category = "entertainment"

    #     # 🔴 Step 4: Now call get_news() with safe variables
    #     response = get_news(country=country, category=category)


    
    elif "weather" in command:
        words = command.split()
        if "in" in words:
            city_index = words.index("in") + 1
            city = " ".join(words[city_index:])
        else:
            city = "Indore"
        response = get_weather(city)

    elif "exit" in command or "bye" in command:
        response = "Goodbye, Aaditya! Shutting down Jarvis functions."
        speak(response)
        # No exit() in Django


    # ---- Folder Create ----
    elif "create folder" in command:
        match = re.search(r'create folder\s+(.+)', command, re.I)
        if match:
            folder_name = match.group(1).strip()
            path = os.path.join(os.path.expanduser("~"), "Desktop")
            response = create_folder(path, folder_name)
            speak(response)

    # ---- Folder Delete ----
    elif "delete folder" in command:
        match = re.search(r'delete folder\s+(.+)', command, re.I)
        if match:
            folder_name = match.group(1).strip()
            path = os.path.join(os.path.expanduser("~"), "Desktop")
            response = delete_folder(path, folder_name)
            speak(response)

    # ---- File Create ----
    # ---- File Create ----
    elif "create file" in command:
        # Example: "Jarvis create file Aadi dot java in College"
        match = re.search(r'create file\s+(.+)\s+in\s+(.+)', command, re.I)
        if match:
            file_with_ext = match.group(1).strip()   # e.g. "aadi dot java"
            folder_name = match.group(2).strip()     # e.g. "college"

            # Replace spoken words with correct symbols
            file_with_ext = file_with_ext.replace(" dot ", ".").replace(" ", "")

            path = os.path.join(os.path.expanduser("~"), "Desktop", folder_name)
            response = create_file(path, file_with_ext, create_folder_if_missing=False)
            speak(response)

    # ---- File Delete ----
    elif "delete file" in command:
        # Example: "Jarvis delete file Aadi dot java in College"
        match = re.search(r'delete file\s+(.+)\s+in\s+(.+)', command, re.I)
        if match:
            file_with_ext = match.group(1).strip()
            folder_name = match.group(2).strip()

            # Replace spoken words with correct symbols
            file_with_ext = file_with_ext.replace(" dot ", ".").replace(" ", "")

            path = os.path.join(os.path.expanduser("~"), "Desktop", folder_name)
            response = delete_file(path, file_with_ext)
            speak(response)

    elif "wifi off" in command or "wi-fi off" in command or "turn off wifi" in command or "turn off wi-fi" in command:
        toggle_wifi("off")
        response = "Wi-Fi turned off"

    elif "wifi on" in command or "wi-fi on" in command or "turn on wifi" in command or "turn on wi-fi" in command:
        toggle_wifi("on")
        response = "Wi-Fi turned on"
     
    elif "turn on bluetooth" in command or "turn off bluetooth" in command:
        response = open_bluetooth_settings()

    elif "volume up" in command:
        volume_control("up")
        response = "Volume increased"

    elif "volume down" in command:
        volume_control("down")
        response = "Volume decreased"

    elif "mute volume" in command:
        volume_control("mute")
        response = "Volume muted"

    elif "shutdown system" in command or "jarvis shutdown system" in command:
        if verify_password():
            speak("Shutting down the system, Sir.")
            os.system("shutdown /s /t 1")
        else:
            speak("Shutdown cancelled due to wrong password.")

    elif "restart system" in command:
        if verify_password():   # password check
            speak("Restarting the system, Sir.")
            os.system("shutdown /r /t 1")
        else:
            response = "Restart cancelled due to wrong password."

    elif "lock system" in command:
        system_control("lock")
        response = "Locking system"

    elif "set brightness" in command:
        try:
            level = int(command.split()[-1])  # e.g., "set brightness 70"
            set_brightness(level)
            response = f"Brightness set to {level} percent"
        except:
            response = "Please say brightness level as a number"

    else:
        response = "Sorry, I can't do that yet."
        speak(response)

    save_to_db(command, response)
    return response
