from django.shortcuts import render

# Create your views here.
import openai
from django.http import JsonResponse
import os
from dotenv import load_dotenv

load_dotenv()  # .env file se API key load karega

openai.api_key = os.getenv("OPENAI_API_KEY")

def ask_openai(request):
    prompt = request.GET.get("prompt")

    if not prompt:
        return JsonResponse({"error": "Prompt required"}, status=400)

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        reply = response['choices'][0]['message']['content']
        return JsonResponse({"reply": reply})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
