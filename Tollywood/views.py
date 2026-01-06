from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Student
from .models import trainer
from django.views.decorators.csrf import csrf_protect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from .models import Series

# Create your views here.
def Mahesh(request):
    return render(request, 'maheshbabu.html')

def Prabhas(request):
    return render(request,'rebal.html')
   
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        age = request.POST.get('age')
        location = request.POST.get('location')
        mobile = request.POST.get('mobile')
        context = {'name':username,'age':age,'location':location,'mobile':mobile}

        # Student.objects.create(name=username,age=age, location=location,mobile=mobile)
        messages.info(request,"sucessfully submited")
        return render(request,'register.html',context)
    return render(request,'register.html')

@login_required(login_url='signin')
def display(request):
    if request.method == 'POST':
        search=request.POST.get('search')
        student=Student.objects.filter(username='search')
        if not student:
            student = Student.objects.filter(age='search')
        if not student:
            student = Student.objects.filter(location='search')
        if not student:
            student = Student.objects.filter(mobile=int('search'))
        
        username = request.POST.get('search')
        age=request.POST.get('search')
        location=request.POST.get('serach')
        mobile=request.POST.get('search')
        # for students in students:
        #     if students== Students.objects.filter(name=username): 
        students = Student.objects.filter((username == username) or (age == age) or (location == location) or (mobile == mobile) )
        
        students = Student.objects.filter(age=age)
        students = Student.objects.filter(location=location)
        students = Student.objects.filter(mobile=mobile)
        context = {'students': students}
        return render(request, 'display.html', context) 
    students = Student.objects.all()
    context = {'students' : students}
    return render(request, 'display.html', context)

def delete(request,id):
    record = Student.objects.get(id = id)
    record.delete()
    return redirect('display')


# def signup(request):
#     if request.method == 'POST':
#         first_name = request.POST.get('first_name')
#         last_name = request.POST.get('last_name')
#         Mobile_num = request.POST.get('Mobile_num')
#         email = request.POST.get('email')
#         username = request.POST.get('username')
#         password = request.POST.get('password')
#         confirm_password = request.POST.get('CPassword')

#         # Check if passwords match
#         if password != confirm_password:
#             messages.error(request, "Passwords do not match!")
#             return render(request, 'signup.html')

#         # Check if username already exists
#         if User.objects.filter(username=username).exists():
#             messages.error(request, "Username already exists.")
#             return render(request, 'signup.html')

#         # Create new user
#         user = User.objects.create_user(username=username, password=password, first_name=first_name, last_name=last_name, email=email)
#         messages.success(request, 'Account created successfully! Please log in.')
#         return redirect('signin')  # Redirect to signin page after successful signup

#     return render(request, 'signup.html')


# def signin(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(request, username=username, password=password)
#         if user is not None:
            
#             request.session['user_id'] = user.id
#             messages.success(request, "Successfully logged in!")
#             return redirect('home')  
#         else:
#             messages.error(request, "Invalid username or password.")
#             return render(request, 'signin.html')

#     return render(request, 'signin.html')
def signin(request):
    
    if request.method == "POST":
        username = request.POST.get('username')
        password= request.POST.get('password')
        # context={'username':username,'password':password}
        # return render(request,'signin.html',context)
        user=authenticate(username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('display')
        messages.error(request,'enter details correctly')
    return render(request,"signin.html")

def edit(request,id):
    student=Student.objects.get(id=id)
    if request.method == 'POST':
        username = request.POST.get('username')
        age = request.POST.get('age')
        location = request.POST.get('location')
        mobile = request.POST.get('mobile')
        student.name=username
        student.age=age
        student.location=location
        student.mobile=mobile
        student.save()
        return redirect('display')
    return render (request, "edit.html",{"student" : student})


# def signin(request):
    
#     if request.method == "POST":
#         username = request.POST.get('username')
#         password= request.POST.get('password')
#         # context={'username':username,'password':password}
#         # return render(request,'signin.html',context)
#         user=authenticate(username=username,password=password)
#         if user is not None:
#             login(request,user)
#             return redirect('display')

#     return render(request,"signin.html")


def signup(request):
    if request.method == "POST":
        firstname = request.POST.get('firstname')
        lastname= request.POST.get('lastname')
        email= request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        cpassword = request.POST.get('cpassword')

        
        # role= request.POST.get('role')
        salary = request.POST.get('salary')
        mobile= request.POST.get('mobile')
        location = request.POST.get('location')
        age= request.POST.get('age')
        

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return render (request,'signup.html')
        if password != cpassword:
            messages.error(request,"Passwords do not match.Please try again")
            return render(request,'signup.html')
        
        user=User.objects.create_user(first_name=firstname,last_name=lastname,username=username,password=password,email=email)
        trainer.objects.create(salary = salary, mobile=mobile, location= location, age=age, uid=user)
        messages.success(request,"Successfully registered! You can now login")
        return redirect('signin')
    return render(request,'signup.html')




def signout(request):
    logout(request)
    return redirect('signin')


# def search(request,id):
    student=Student.objects.create()

# def first(request):
    return render(request,'first.html')
    
def homepage(request):
    return render(request,'homepage.html')\
    
def media(request):
    return render(request, '')
#  MEDIA_URL = 'media'
# MEDIA_ROOT= BASE_DIR/"media/"
# in html form <form method ="post " enctype="multipart/form-data">


# def signup(request):
#     if request.method == "POST":
#         firstname = request.POST.get('firstname')
#         lastname= request.POST.get('lastname')
#         email= request.POST.get('email')
#         username = request.POST.get('username')
#         password = request.POST.get('password')
#         cpassword = request.POST.get('cpassword')

#         role=request.POST.get('role')
#         salary=request.POST.get('salary')
#         location=request.POST.get('location')
#         mobile=request.POST.get('mobile')
#         age=request.POST.get('age')

        
#         if User.objects.filter(username=username).exists():
#             messages.error(request, 'Username already exists')
#             return render (request,'signup.html')
#         if password != cpassword:
#             messages.error(request,"Passwords do not match.Please try again")
#             return render(request,'signup.html')
#         user=User.objects.create_user(firstname=firstname,lastname=lastname,username=username,password=password,email=email)
#         trainer.objects.create(role=role,salary=salary,location=location,mobile=mobile,age=age,uid=user)
#         messages.success(request,"Successfully registered! You can now login")
#         return redirect('signin')
#     return render(request,'signup.html')

def series(request):
    if request.method =="POST":
        name= request.POST.get('name')
        image= request.FILES.get('image')
        videos = request.FILES.get('videos')
        Series.objects.create(name=name, image=image, videos=videos)
    return render(request,"media.html")

def display1(request):
    data = Series.objects.all()
    return render(request, "display2.html", {'data':data})