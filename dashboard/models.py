from django.conf import settings
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Notes(models.Model):
    user =  models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
   
    

    def __str__(self):
        return self.title
    
class Question(models.Model):
    SUBJECT_CHOICES = [
        ('C','C'),
        ('PY','PY'),
        ('DBMS','DBMS'),
        ('OS','OS'),
    ]
    OPTION_CHOICES= [
        ('A','option_a'),
        ('B','option_b'),
        ('C','option_c'),
        ('D','option_d'),

    ]
    subject = models.CharField(max_length=50,choices=SUBJECT_CHOICES)
    question = models.TextField(max_length=200)
    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    option_d = models.CharField(max_length=200)
    correct_option = models.CharField(max_length=1,choices=OPTION_CHOICES)
    # explanation = models.TextField(max_length=300)
    correct_answer = models.CharField(max_length=200)

    

    def __str__(self):
        return self.question

class Questions(models.Model):
    subject = models.CharField(max_length=100)
    text = models.TextField()
    option1 = models.CharField(max_length=200)
    option2 = models.CharField(max_length=200)
    option3 = models.CharField(max_length=200)
    option4 = models.CharField(max_length=200)
    correct_ans= models.CharField(max_length=200)
    difficulty = models.IntegerField(default=1)

class TutorHistory(models.Model):
    question = models.TextField()
    answer = models.TextField()
    created_at = models.DateTimeField(auto_now_add = True)


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
