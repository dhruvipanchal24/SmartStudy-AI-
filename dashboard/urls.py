from django.urls import path
from .views import student_dashboard,notes_view
from . import views

urlpatterns = [
    path('',views.student_dashboard,name='dashboard'),
    path('notes/',views.notes_view,name='notes'),
    path('edit_note/<int:id>/',views.edit_note,name='edit_note'),
    path('delete-note/<int:id>/',views.delete_note,name='delete_note'),
    path('quiz-home/',views.quiz_home,name='quiz_home'),
    path('quiz-questions/<str:subject_code>/',views.quiz_questions,name='quiz_questions'),
    path('question/<int:q_id>/next/',views.next_question,name='next_question'),
    path('question/<int:q_id>/prev/',views.prev_question,name='prev_question'),
    path('ai-test/',views.ai ,name="ai"),
    path('ai-test/questions/<int:qid>/',views.ai_question,name="ai_question"),
    path('ai-test/check/<int:qid>/',views.check_ans,name="check_ans"),
    path('ai-test/result/',views.ai_result,name="ai_result"),
    path('ai-tutor/',views.ai_tutor ,name="ai-tutor"),
    path('api/ai-tutor/',views.ai_tutor_api ,name="ai-tutor-api"),
    path('ai-assignment/',views.ai_assi,name='ai-assignment'),
    path('ai-assignment/ai-content/',views.ai_content,name='ai_conten'),
    path('about-us/',views.about,name='aboutus'),
    path('feature/',views.feature,name='features'),
    path('contect/',views.contect,name='contect'),
    path('edu-chatbot/',views.Planner,name='Planner'),
    path('chatbot/',views.chatbot,name="chatbot"),
    
   
    
]

