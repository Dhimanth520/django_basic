from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import StudentForms

def home(request):
    return render(request,"home.html")

# Create your views here.


def about(request):
    return HttpResponse("This is page function")

def contact(request):
    return HttpResponse("This is contact function")


def greet(request,name):
    # return HttpResponse(f"hello {name} wlcome to the django page ")
    return render(request,"home.html",{"name":name})


def profile(request,name,age):
    return render(request,"home.html",{"name":name,"age":age})



def search_template(request):
    context=request.GET.get("context","")
    return render(request,"search.html",{"comntext":context})


from .models import Student

# def student_list(request):
#     students = Student.objects.all()  # Get all students from DB
#     return render(request, "students1.html", {"students": students})

# def add_student(request):
#     if request.method=="POST":
#         name=request.POST.get("name")
#         age=request.POST.get("age")
#         email=request.POST.get("email")
#         Student.objects.create(name=name,age=age,email=email)
#         return redirect("/students/")
#     return render(request,"add_student.html")

def add_student(request):
    if request.method=="POST":
        form=StudentForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/student/")
    else:
        form=StudentForms()
    return render(request,"add_student.html",{"form":form}) 


# def student_list(request):
#     students=Student.objects.all()
#     return render(request,"student.html",{"students":students})

from django.shortcuts import render
from .models import Student


from django.contrib.auth.decorators import login_required

@login_required(login_url='/login/')
def student_list(request):
    query = request.GET.get('q')  # 'q' comes from search form input
    if query:
        students = Student.objects.filter(name__icontains=query)
    else:
        students = Student.objects.all()

    return render(request, 'student.html', {'students': students})



# def edit(request,student_id):
#     student=Student.objects.get(id=student_id)
#     if request.method=="POST":
#         student.name=request.POST.get("name")
#         student.age=request.POST.get("age")
#         student.email=request.POST.get("email")
#         student.save()
#         return redirect("/student/")
#     return render(request,"edit.html",{"student":student})


def edit(request,student_id):
    student=Student.objects.get(id=student_id)
    if request.method=="POST":
        form=StudentForms(request.POST,instance=student)
        if form.is_valid():
            form.save()
            return redirect("/student/")
    else:
        form=StudentForms(instance=student)
    return render(request,"edit.html",{"form":form})   




from django.contrib.auth import authenticate, login, logout

def user_login(request):
    if request.method=="POST":
        username=request.POST.get("username")
        password=request.POST.get("password")
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect("student_list")
        else:
            return render(request,"login.html",{"error":"credentials dont match"})
    return render(request,"login.html")    


def user_logout(request):
    logout(request)  # removes session info
    return redirect('login')


from django.contrib.auth.models import User

def signup(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        email = request.POST['email']
        User.objects.create_user(username=username, password=password, email=email)
        return redirect('login')
    return render(request, 'signup.html')

