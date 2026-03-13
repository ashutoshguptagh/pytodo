from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import todo
from django.contrib.auth.decorators import login_required
# Create your views here.

@login_required
def home(request):
    if request.method == 'POST':
        task = request.POST.get('task')

        if task:  # empty task prevent
            todo.objects.create(
                user=request.user,
                todo_name=task
            )

        # 🔥 MOST IMPORTANT LINE
        return redirect('home')

    # 👇 sirf GET request ke liye
    all_todos = todo.objects.filter(user=request.user)
    context = {
        'todos': all_todos
    }
    return render(request, 'todoapp/todo.html', context)


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if len(password) < 3:
            messages.error(request, "Password must be at least 3 characters.")
            return redirect('register')
        get_user_byusername = User.objects.filter(username=username)
        if get_user_byusername:
            messages.error(request, "Username already registered.")
            return redirect('register')
        get_user_byemail = User.objects.filter(email=email)
        if get_user_byemail:
            messages.error(request, "Email already registered.")
            return redirect('register')

        new_user = User.objects.create_user(username=username, email=email, password=password)
        new_user.save()
        messages.success(request, "User registered successfully. Login now.")
        return redirect('login')
    return render(request, 'todoapp/register.html', {})

def logoutpage(request):
    logout(request)
    return redirect('login')

def loginpage(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        validate_user = authenticate(username=username, password=password)
        if validate_user is not None:
            login(request, validate_user)
            return redirect('home')
        
        else:
            messages.error(request, "User doesn't exit, please try again.")
            return redirect('login')

    return render(request, 'todoapp/login.html', {})

@login_required
def delete_task(request, name):
    get_todo = todo.objects.get(user=request.user, todo_name=name) #todo_name is field name in model,py
    get_todo.delete()
    return redirect('home')

@login_required
def update_task(request, name):
    get_todo = todo.objects.get(user=request.user, todo_name=name)
    get_todo.status = True
    get_todo.save()
    return redirect('home')