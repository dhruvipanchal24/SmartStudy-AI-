from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username','email','role','password1','password2')

        widgets = {
            'username':forms.TextInput(attrs={'class':'input-field'}),
            'email':forms.EmailInput(attrs={'class':'input-field'}),
            'role':forms.Select(attrs={'class':'input-field'}),
            'password1':forms.PasswordInput(attrs={'class':'input-field'}),
            'password2':forms.PasswordInput(attrs={'class':'input-field'}),

        }
        # def __init__(self,*args,**kwargs):
        #     super().__init__(*args,**kwargs)

        #     self.fields['role'].choices = [
            
        #      choice for choice  in self.fields['role'].choices
        #      if choice[0] != 'admin'
        #     ]
        #     for field in self.fields.values():

        #      field.widget.attrs.update({'class':'input-field'})


        