from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
import json

from fundwise.ai_engine.responder import generate_bot_reply
from fundwise.ai_engine.analytics import log_chat
  # make sure this exists

@csrf_exempt
def chatbot_response(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            user_message = data.get("message", "")

            if not user_message:
                return JsonResponse({"response": "Please type something."}, status=400)

            bot_response = generate_bot_reply(user_message)
            return JsonResponse({"response": bot_response})
        except Exception as e:
            print("Error in /chatbot/ view:", str(e))  # Shows in terminal
            return JsonResponse({"response": "Sorry, something went wrong."}, status=500)


def chat_page(request):
    return render(request, 'chatbot.html')
