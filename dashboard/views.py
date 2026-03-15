from django.shortcuts import render,redirect,get_object_or_404
from .models import Notes,Question,Questions,TutorHistory
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
import random
from .forms import ContectForm
from django.core.paginator import Paginator
from .chatbot import chatbot_responce
import json
from django.views.decorators.csrf import csrf_exempt


@login_required(login_url='login')
def student_dashboard(request):
    return render(request,'des/student_dashboard.html')

# Create your views here.

def  notes_view(request):
    if request.method == "POST":
        title = request.POST.get('title')
        content =  request.POST.get('content')
        if title and content:


          Notes.objects.create(user= request.user,title=title, content=content)
          return redirect("notes")

    notes = Notes.objects.filter(user = request.user).order_by('-created_at')
    return render (request,'des/notes.html',{'notes':notes,'edit_note':None})

def edit_note(request,id):
    note = get_object_or_404(Notes,id=id)
    notes = Notes.objects.all()

    if request.method == "POST":
        # print(request.POST)
        note.title = request.POST.get('title')
        note.content = request.POST.get('content')

       
        note.save()
       
        return redirect('notes')
    return render(request,'des/notes.html',{'edit_note':note,'notes':notes})

def delete_note(request,id):
    note = get_object_or_404(Notes,id=id)
    note.delete()
    return redirect('notes')

def quiz_home(request):
    return render(request,'des/quiz_home.html')

def quiz_questions(request,subject_code):
    
    show_answer = False
    selected_option = None
    is_correct= False
    question = Question.objects.first()
    show_answer= False
    correct_answer  = ""
    questions = Question.objects.all()
    question_list = Question.objects.filter(subject=subject_code)
    questions = random.sample(list(questions),min(len(questions),10))
    
    paginator = Paginator(question_list,1)
    page_number  = request.GET.get('page',1)
    page_obj = paginator.get_page(page_number)
    context = {'questions':page_obj}
    
    if request.method == "POST":
      show_result = True
      selected_option = request.POST.get('answer')
      current_question = page_obj[0]
      if selected_option == current_question.correct_option:is_correct=True
      context = {
         'questions':page_obj,
         'show_result':show_result,
         
         'selected_option':selected_option,
         'is_correct': (selected_option == current_question.correct_option)
      }

    return render (request,'des/quiz_questions.html',context)

# for next and prev question
def next_question(reqest,q_id):
  next_q = Question.objects.filter(id__gt = q_id).first()
  return redirect('quiz_questions',q_id=next_q.id)
def prev_question(reqest,q_id):
  prev_q = Question.objects.filter(id__lt = q_id).last()
  return redirect('quiz_questions',q_id=prev_q.id)

# AI question load

def ai(request):
   return render(request,'des/ai_text.html')

def ai_question(request,qid):
   total = Questions.objects.count()
   que = get_object_or_404(Questions,id=qid)

   if request.method == "POST":
      selected = request.POST.get("submit")
      if selected == que.correct_ans:
         request.session['score'] = request.session.get('score',0)+1

      if "next" in request.POST:
         return redirect('ai_question',qid=qid+1)
      else:
         return redirect('ai_result')
   return render(request,'des/ai_question.html',{'question':que,"qid":qid,"total":total})

def ai_result(request):
   score = request.session.get('score',0)
   request.session['score'] = 0

   

   return render(request,'des/ai_result.html',{"score":score})

def ai_home(request):
   return render(request,'des/ai_text.html')

def check_ans(reqest,qid):
   return redirect('des/ai_question.html',qid=qid+1)

def ai_tutor(request):
   return render(request,'des/ai_tutor.html')

def ai_tutor_api(request):
   question = request.GET.get("question","").lower()
   if "python" in question:
      answer = "Python is a hight-level programing language used for web ,AI and data science."

   elif "Django" in question:
      answer = "Django is a python web framework used to bulid secure web applications."
   
   elif "loop" in question:
      answer = "A loop is used to repeat a block of code."

   elif "oops" in question:
      answer = "OOps is object oriend programimng system."
        
   else:
      answer = "This is smart generated responce based on your question"

   TutorHistory.objects.create(
          question = question,
          answer = answer
       )

   return JsonResponse({"answer": answer})

# def generate_assi(topic):
#     return f"""
#    Assingment Topic:{topic}

#    Introduction : 
#     {topic} is an important concept in modern technology.

#    Defination :
#     {topic} referes to a concept related to {topic.lower()}.

#    Explanation :
#      {topic} is widely used and has many apllications. 

#    Advantages :
#     -Easy to Use.
#     -Efficient
#     -Useful

#    Conclusion :
#     {topic} is very important.

#     """

def ai_assi(request):
    
    return render(request,'des/ai_assin.html')

def ai_content(request):
   topic = request.POST.get('topic')
   # print("Topic=" ,topic)

  
   return render(request,'des/ai_conent.html',{'topic':topic})

def about(request):
   return render(request,'des/aboutus.html')

def feature(request):
   return render(request,'des/feature.html')

def contect(request):
   if request.method == 'POST':
      form = ContectForm(request.POST)
      if form.is_valid():
         form.save()
         return render(request,'des/contect.html',{
            'success':True,
            'form':ContectForm()
         })
      return render(request,'des/contect.html',{'form':form})
   else :
       form = ContectForm()
       return render(request,'des/contect.html',{'form':form})
   
def Planner(request):
   return render(request,'des/Planner.html')

@csrf_exempt
def chatbot(request):
   
   if request.method == "POST":
       data = json.loads(request.body)
       user_message = data.get("message")

       reply = f" {user_message}"

       

   return chatbot_responce(request)
   
   
 



      








