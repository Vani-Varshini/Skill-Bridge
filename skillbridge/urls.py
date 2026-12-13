from django.urls import path
from django.contrib import admin
from django.contrib.auth import views as auth
from portal import views
urlpatterns=[path('admin/',admin.site.urls),path('',views.home,name='home'),path('register/',views.register,name='register'),path('login/',auth.LoginView.as_view(template_name='portal/login.html'),name='login'),path('logout/',auth.LogoutView.as_view(),name='logout'),path('dashboard/',views.dashboard,name='dashboard'),path('jobs/new/',views.edit_job,name='new_job'),path('jobs/<int:pk>/',views.detail,name='detail'),path('jobs/<int:pk>/edit/',views.edit_job,name='edit_job'),path('jobs/<int:pk>/apply/',views.apply,name='apply'),path('applications/<int:pk>/status/',views.status,name='status')]
