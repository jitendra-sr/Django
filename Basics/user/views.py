from django.shortcuts import render, redirect
# from django.http import HttpResponse
from .models import User

def welcome(request):    
    if(request.method == "GET"):
        search_query = request.GET.get('search')
        if search_query:
            users = User.objects.filter(username__icontains=search_query)
        else:
            users = User.objects.all()
    else:
        users = User.objects.all()

    context={
        'page_title': "Welcome Page",
        'users': users,
    }
    return render(request, 'welcome.html', context)

def signup(request):
    if(request.method == "POST"):
        data = request.POST
        profile_pic = request.FILES.get('profile_pic')
        file = request.FILES.get('file')

        User.objects.create(
            username = data.get('username'),
            email = data.get('email'),
            profile_pic = profile_pic,
            file = file,
            password = data.get('password')
        )
        print("User created successfully!")
        return redirect('/welcome/')

    context={
        'page_title': "Signup Page"
    }
    return render(request, 'signup.html', context)

def login(request):
    if(request.method == "POST"):
        data = request.POST
        email = data.get('email')
        password = data.get('password')

        try:
            user = User.objects.get(email=email, password=password)
            print("Login successful!")
            return redirect('/welcome/')
        except User.DoesNotExist:
            print("Invalid credentials. Please try again.")

    context={
        'page_title': "Login Page"
    }
    return render(request, 'login.html', context)

def delete_user(request, id):
    try:
        user = User.objects.get(id=id)
        user.delete()
        print("User deleted successfully!")
    except User.DoesNotExist:
        print("User not found.")
    return redirect('/welcome/')

def update_user(request, id):
    try:
        user = User.objects.get(id=id)
    except User.DoesNotExist:
        print("User not found.")
        return redirect('/welcome/')

    if(request.method == "POST"):
        data = request.POST
        profile_pic = request.FILES.get('profile_pic')
        file = request.FILES.get('file')

        user.username = data.get('username')
        user.email = data.get('email')
        if profile_pic:
            user.profile_pic = profile_pic
        if file:
            user.file = file
        user.password = data.get('password')
        user.save()
        print("User updated successfully!")
        return redirect('/welcome/')

    context={
        'page_title': "Update User",
        'user': user,
    }
    return render(request, 'update-user.html', context)