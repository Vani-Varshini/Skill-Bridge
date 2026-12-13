from django.db import models
from django.contrib.auth.models import User
class Profile(models.Model):
 user=models.OneToOneField(User,on_delete=models.CASCADE)
 role=models.CharField(max_length=12,choices=[('candidate','Candidate'),('recruiter','Recruiter')])
class Job(models.Model):
 owner=models.ForeignKey(User,on_delete=models.CASCADE)
 title=models.CharField(max_length=120)
 company=models.CharField(max_length=120)
 location=models.CharField(max_length=100)
 description=models.TextField()
 active=models.BooleanField(default=True)
 created=models.DateTimeField(auto_now_add=True)
 def __str__(self): return self.title
class Application(models.Model):
 job=models.ForeignKey(Job,on_delete=models.CASCADE)
 candidate=models.ForeignKey(User,on_delete=models.CASCADE)
 cover_letter=models.TextField()
 status=models.CharField(max_length=20,choices=[('pending','Pending'),('shortlisted','Shortlisted'),('rejected','Rejected')],default='pending')
 created=models.DateTimeField(auto_now_add=True)
 class Meta:
  constraints=[models.UniqueConstraint(fields=['job','candidate'],name='unique_application')]
