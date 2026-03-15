from django.shortcuts import render,redirect
from django.contrib.auth import login,authenticate
from .forms import SignupForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
# from django.contrib.auth.views import LoginView




# Create your views here.


def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            
            return redirect('login')
    else:
            form = SignupForm()

    return render(request,'accounts/signup.html',{'form':form})

# def dashboard_view(request):
#      return render(request,'student_dashboard.html')

def login_view(request):
    form = AuthenticationForm()
    if request.method == "POST": 
               form = AuthenticationForm(request,data=request.POST)
               if form.is_valid():
                 user = form.get_user()
                 login(request,user)
                 return redirect('dashboard')
               else :
                    return render(request,"reg/login.html",{"form":form,"error":"Invalid Username or password"})

    return render(request,"reg/login.html",{'form' : form})

# @login_required(login_url='login')
# def dashboard_view(request):
#      if request.user.is_aunthenticated:
#           return render(request,'')