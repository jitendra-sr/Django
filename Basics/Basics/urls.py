"""
URL configuration for Basics project.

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

# manually added
from home.views import *
from user.views import *

urlpatterns = [
    path('admin/', admin.site.urls),

    # manually added
    path('', home, name='home'),
    path('template-view/', template_view, name='template-view'),
    path('data-passing/', data_passing_from_view_to_template, name='data-passing'),
    path('extended-template/', extended_template_view, name='extended-template'),

    path('welcome/', welcome, name='welcome'),
    path('signup/', signup, name='signup'),
    path('login/', login, name='login'),
    path('delete-user/<int:id>/', delete_user, name='delete-user'),
    path('update-user/<int:id>/', update_user, name='update-user'),

]
