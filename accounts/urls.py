from django.urls import path
from .views import signup_view,login_view
# from .views import CustomLoginView
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path( 'signup/',views.signup_view,name='signup'),
    # path('dashboard/',views.dashboard_view , name='dashboard'),
    path('login/',views.login_view,name='login'),
    
    path('password_reset/',auth_views.PasswordResetView.as_view(),name='password_reset')
]