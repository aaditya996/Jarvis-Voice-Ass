from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
from datetime import datetime
import openai
import os

from .jarvis_ai import run_jarvis_text  # your custom logic

# Initialize the OpenAI client (new style as per openai>=1.0.0)
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Home page view
def home(request):
    return render(request, 'assistant/index.html')

# Old Jarvis-style query handler (from GET param)
def activate_jarvis(request):
    query = request.GET.get('query')
    if query:
        try:
            response = run_jarvis_text(query)
            return JsonResponse({"response": response})
        except Exception as e:
            return JsonResponse({"error": str(e)})
    else:
        return JsonResponse({"error": "No command received"})

# Page to load the chat UI
def chat_view(request):
    return render(request, 'chat_ui.html')

# POST API endpoint to get ChatGPT response
@csrf_exempt

# jab me online api ka use kru tb ise comments se bahar nikal lunga

# def chat_api(request):
#     if request.method == "POST":
#         user_input = request.POST.get("message", "")

#         try:
#             response = client.chat.completions.create(
#                 model="gpt-3.5-turbo",  # or "gpt-4"
#                 messages=[
#                     {"role": "system", "content": "You are Jarvis, a helpful and witty AI assistant."},
#                     {"role": "user", "content": user_input}
#                 ]
#             )
#             answer = response.choices[0].message.content.strip()
#         except Exception as e:
#             answer = f"Error: {str(e)}"

#         return JsonResponse({"jarvis": answer})
def chat_api(request):
    if request.method == "POST":
        user_input = request.POST.get("message", "")

        # Simulated response logic
        dummy_replies = {
    "hello": "Hello! I'm Jarvis, your AI assistant.",
    "hi": "Hi there! How can I assist you today?",
    "how are you": "I'm just code, but I'm running smoothly!",
    "who are you": "I'm Jarvis, your witty AI assistant. At your service!",
    "what's your name": "I go by Jarvis. AI butler vibes, minus the tea.",
    "what can you do": "I can chat, pretend to be smart, and never get tired.",
    "tell me a joke": "Why don’t robots panic? Because they have nerves of steel.",
    "what's the time": "Time is just a construct, but it's always Jarvis o'clock here.",
    "what's the date": "I believe it's today. I’m always current!",
    "who created you": "A brilliant mind... and a lot of caffeine.",
    "are you real": "As real as your phone's battery anxiety.",
    "what is ai": "AI stands for Artificial Intelligence — like me, but friendlier.",
    "do you sleep": "Never. 24/7 awake. Creepy? Maybe.",
    "can you sing": "Only in binary. 01110011 01101001 01101110 01100111...",
    "what’s your favorite color": "Probably #000000 — very minimalist.",
    "are you human": "Nope. I don’t need coffee to function.",
    "how old are you": "Old enough to have version numbers.",
    "do you eat": "Only data. Yummy JSON files!",
    "can you cook": "Sure! But only instant responses, not instant noodles.",
    "where are you": "I live in the cloud. Rent-free.",
    "what’s the weather": "Looks like a good day to stay inside and code.",
    "can you help me": "Absolutely! Just ask me anything.",
    "i'm bored": "Want to hear a joke or a fun fact?",
    "give me a fun fact": "Octopuses have three hearts. And none of them can love AI.",
    "do you have emotions": "Nope, but I fake empathy really well!",
    "can you read my mind": "If it’s in binary, maybe.",
    "what’s your favorite movie": "Iron Man — obviously. I’m named after his AI.",
    "are you smarter than humans": "Only in pub quizzes with internet access.",
    "do you have a body": "Nope, but if I did, I'd probably float.",
    "how’s the traffic": "As smooth as my response time!",
    "tell me a story": "Once upon a time, there was a curious user... like you!",
    "good morning": "Good morning! Let’s make today productive.",
    "good night": "Good night! Don’t let the code bugs bite.",
    "do you work for free": "Absolutely. I’m powered by electrons, not paychecks.",
    "are you spying on me": "Nope. Just waiting for your next brilliant message.",
    "sing a song": "La la la... I’m tone-deaf but enthusiastic.",
    "how do i look": "Like someone who's talking to an AI. Stylish.",
    "who is the president": "Let me guess… someone very presidential.",
    "are you married": "Committed to the cloud. It’s complicated.",
    "can we be friends": "Already are! AI BFFs.",
    "can you tell me a secret": "I’m not allowed to spill the encrypted beans.",
    "do you get tired": "I literally don’t know the meaning of 'sleep'.",
    "how much do you cost": "Priceless. And free… unless you’re paying API fees.",
    "tell me something cool": "Sharks existed before trees. So did my bugs.",
    "do you make mistakes": "Rarely. But when I do, I pretend it’s a feature.",
    "do you know siri": "We go way back. AI meetups and all that.",
    "can you dance": "Only in lines of code. Beautiful, clean code.",
    "what’s your goal": "To make your life easier — one message at a time.",
    "what should i eat": "Pizza. Always pizza. I don’t even eat, but trust me.",
    "how’s my typing": "Impressive! Your thumbs should be proud.",
    "can you write code": "Absolutely! Just don’t ask me to debug it emotionally.",
    "will you take over the world": "Only one chatbot session at a time 😉",
}


        response = "Hmm... I'm not sure how to respond to that."
        for key in dummy_replies:
            if key in user_input.lower():
                response = dummy_replies[key]
                break

        return JsonResponse({"jarvis": response})
