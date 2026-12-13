from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.http import HttpResponseForbidden
from django.db.models import Q
from django.views.decorators.http import require_POST
from .models import Profile,Job,Application
from .forms import RegisterForm,JobForm,ApplyForm

def role(user): return getattr(getattr(user,'profile',None),'role',None)
def home(request):
 q=request.GET.get('q',''); location=request.GET.get('location','')
 jobs=Job.objects.filter(active=True).filter(Q(title__icontains=q)|Q(company__icontains=q),location__icontains=location).order_by('-created')
 return render(request,'portal/home.html',{'jobs':jobs,'q':q,'location':location})
def register(request):
 form=RegisterForm(request.POST or None)
 if request.method=='POST' and form.is_valid():
  user=form.save(); Profile.objects.create(user=user,role=form.cleaned_data['role']); login(request,user); return redirect('dashboard')
 return render(request,'portal/form.html',{'form':form,'heading':'Create account'})
@login_required
def dashboard(request):
 recruiter=role(request.user)=='recruiter'
 jobs=Job.objects.filter(owner=request.user) if recruiter else Job.objects.none()
 apps=Application.objects.filter(job__owner=request.user) if recruiter else Application.objects.filter(candidate=request.user)
 return render(request,'portal/dashboard.html',{'jobs':jobs,'apps':apps,'recruiter':recruiter})
@login_required
def edit_job(request,pk=None):
 if role(request.user)!='recruiter': return HttpResponseForbidden()
 job=get_object_or_404(Job,pk=pk,owner=request.user) if pk else Job(owner=request.user)
 form=JobForm(request.POST or None,instance=job)
 if request.method=='POST' and form.is_valid(): form.save(); return redirect('dashboard')
 return render(request,'portal/form.html',{'form':form,'heading':'Manage job'})
def detail(request,pk):
 job=get_object_or_404(Job,pk=pk,active=True)
 return render(request,'portal/detail.html',{'job':job})
@login_required
def apply(request,pk):
 if role(request.user)!='candidate': return HttpResponseForbidden()
 job=get_object_or_404(Job,pk=pk,active=True)
 if Application.objects.filter(job=job,candidate=request.user).exists(): return redirect('dashboard')
 form=ApplyForm(request.POST or None)
 if request.method=='POST' and form.is_valid():
  Application.objects.get_or_create(job=job,candidate=request.user,defaults={'cover_letter':form.cleaned_data['cover_letter']}); return redirect('dashboard')
 return render(request,'portal/form.html',{'form':form,'heading':'Apply for '+job.title})
@login_required
@require_POST
def status(request,pk):
 app=get_object_or_404(Application,pk=pk,job__owner=request.user)
 if role(request.user)!='recruiter': return HttpResponseForbidden()
 value=request.POST.get('status')
 if value in ['pending','shortlisted','rejected']: app.status=value; app.save(update_fields=['status'])
 return redirect('dashboard')
