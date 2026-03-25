"""
URL configuration for hireflow_ai project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path
from accounts import views as acc_views
from recruiter import views as rec_views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', acc_views.home, name='home'),
    path('register/', acc_views.register, name='register'),
path('login/', acc_views.login_view, name='login'),
path('logout/', acc_views.logout_view, name='logout'),

path('create/', acc_views.create_profile, name='create'),
path('profile/', acc_views.profile, name='profile'),

path('dashboard/', rec_views.dashboard, name='dashboard'),
path('candidate/<int:id>/', rec_views.candidate_detail, name='candidate_detail'),
]
