from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Post

class ContactForm(forms.Form):
    name = forms.CharField(label="name", max_length=100, required=True)
    email = forms.EmailField(label="email", required=True)
    message = forms.CharField(label="message", max_length=500, required=True)
    
class RegisterForm(UserCreationForm):
    email = forms.EmailField(max_length=100, required = True)
    profile_pic = forms.ImageField(required=False)
    class Meta :
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'profile_pic']


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'image']