from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    
    # Your existing URLs
    path('students/', views.studentform, name='studentform'),
    path('course/', views.courseschedule, name='courseschedule'),
    path('enrollmentapp/', views.enrollmentapp, name='enrollmentapp'),
    path('studentorgs/', views.studentorgs, name='studentorgs'),
    path('parentinfoform/', views.parentinfoform, name='parentinfoform'),
]
