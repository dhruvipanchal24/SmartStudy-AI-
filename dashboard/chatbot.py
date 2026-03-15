from django.http import JsonResponse 
import json

def chatbot_responce(request):
  if request.method=="POST":
    try: 
        data = json.loads(request.body)
        user_message = data.get('message','').lower()


        if 'hi' in user_message or 'hello' in user_message:
            reply = "Hi there! How can i help you  with your studies today?"
        elif 'dbms' in user_message:
            reply = "DBMS is about managing databases .would you like to take a DBMS QUIZ?"
        elif 'python' in user_message:
            reply = "Python is great! I can help you wth loops or functions."
        else:
            reply = f"I reccevied your message:{user_message}.ask me about Python or DBMS!"


        return JsonResponse({'reply':reply})
    except Exception as e:
       return JsonResponse({'error':str(e)},status=400)
  return JsonResponse({'error':'Invalid request'},status=400)