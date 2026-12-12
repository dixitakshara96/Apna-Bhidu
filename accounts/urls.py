"""
URL configuration for apnabhidu project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path,include
from . import views


urlpatterns = [
    
    # path('create/student/', views.create_student , name = 'create_student'),
    path('signup/', views.signup , name = 'signup'),
    path('signup', views.signup , name = 'signup'),
    path('login/', views.login , name = 'login'),
    path('logout/', views.logout , name = 'logout'),
    path('dashboard/', views.dashboard, name = 'dashboard'),
    path('student/<int:pk>/', views.get_details, name='student_details'),
    path('mentor/<int:sk>/<int:ck>/<str:status>/', views.mentor_change_status, name='mentor_details'),
    path('admin/assign/', views.admin_mentor_assign, name='admin_mentor_assign'),

]
