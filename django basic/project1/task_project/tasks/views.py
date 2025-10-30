from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from .models import Task
from .forms import TaskForm

# ========== Authentication views ==========

def signup_view(request):
    # Signup: simple implementation (no fancy validation)
    if request.method == 'POST':
        username = request.POST.get('username').strip()
        email = request.POST.get('email').strip()
        password = request.POST.get('password')
        # create_user hashes password automatically
        if not User.objects.filter(username=username).exists():
            User.objects.create_user(username=username, email=email, password=password)
            return redirect('login')
        else:
            return render(request, 'tasks/signup.html', {'error': 'Username taken'})
    return render(request, 'tasks/signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  # sets session
            return redirect('task_list')
        else:
            return render(request, 'tasks/login.html', {'error': 'Invalid credentials'})
    return render(request, 'tasks/login.html')

def logout_view(request):
    logout(request)  # clears session
    return redirect('login')

# ========== Task CRUD views ==========

@login_required(login_url='login')
def task_list(request):
    """
    Show current user's tasks, allow search by title/description and filter by status.
    """
    q = request.GET.get('q', '').strip()
    status = request.GET.get('status', 'all')  # 'all', 'completed', 'pending'
    tasks = Task.objects.filter(user=request.user)  # start with user's tasks

    if q:
        # search in title OR description
        tasks = tasks.filter(Q(title__icontains=q) | Q(description__icontains=q))

    if status == 'completed':
        tasks = tasks.filter(completed=True)
    elif status == 'pending':
        tasks = tasks.filter(completed=False)

    # pagination (optional simple version)
    # Let's show 10 per page:
    from django.core.paginator import Paginator
    paginator = Paginator(tasks, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'tasks/task_list.html', {'page_obj': page_obj, 'q': q, 'status': status})

@login_required(login_url='login')
def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)  # create Task instance but don't save yet
            task.user = request.user        # set owner to currently logged-in user
            task.save()                     # now save to DB
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form, 'is_edit': False})

@login_required(login_url='login')
def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)  # ensure user owns task
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()  # updates existing task
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form, 'is_edit': True})

@login_required(login_url='login')
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})

@login_required(login_url='login')
def toggle_complete(request, pk):
    # toggle completed state using a POST (or GET depending on UI)
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')
