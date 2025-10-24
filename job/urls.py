"""
URL configuration for job project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path, include
from account.views import login_page
from account.views import register_page
from django.http import JsonResponse


# ✅ Define the home view here
def home(request):
    return JsonResponse({"message": "Welcome to the Job Recruitment API"})

urlpatterns = [
      path('', home), # This line defines the home view that returns a welcome message
    path('admin/', admin.site.urls),
    path('api/', include('account.urls')),  #this line includes login & register URLs
     path("login/", login_page   ,name="loginpage   "),
     path("register/", register_page,  name="registerpage   "),
]


