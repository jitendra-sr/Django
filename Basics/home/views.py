from django.shortcuts import render

from django.http import HttpResponse # manually added

# Create your views here.

def home(request):
    return HttpResponse("<h1>This is home page</h1>")

def template_view(request):
    return render(request, 'template_view.html')

def data_passing_from_view_to_template(request):
    details = {
        'name': 'Jiten',
        'age': 22,
        'city': 'Mathura',
        'skills': ['Python', 'Django', 'JavaScript', 'ReactJS'],
        'is_active': True,
        'about': 'I am a web developer. I love coding and building web applications.',  
    }
    return render(request, 'data_passing.html', details)
    # return render(request, 'data_passing.html', context={'data': details})

def extended_template_view(request):
    context = {
        'page' : 'Extended Title'
    }
    return render(request, 'extended.html', context)