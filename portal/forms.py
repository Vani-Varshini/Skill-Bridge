from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Job,Application
class RegisterForm(UserCreationForm):
 role=forms.ChoiceField(choices=[('candidate','Candidate'),('recruiter','Recruiter')])
class JobForm(forms.ModelForm):
 class Meta:
  model=Job
  fields=['title','company','location','description','active']
class ApplyForm(forms.ModelForm):
 class Meta:
  model=Application
  fields=['cover_letter']
