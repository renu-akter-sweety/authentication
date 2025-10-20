from django.shortcuts import render,redirect
from booking.models import *
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required

# Create your views here.
def basepage(req):
    return render(req,'base.html')

def sign_up_page(req):
    if req.method == "POST":
        full_name = req.POST.get('full_name')
        username = req.POST.get('username')
        phone_number = req.POST.get('phone_number')
        password = req.POST.get('password')
        confirm_password = req.POST.get('confirm_password')
        email = req.POST.get('email')
        username_exists = EventUserModel.objects.filter(username=username).exists()

        if password == confirm_password:

            if username_exists:
                print("username already exists.")
                return redirect("signupurl")
            else:
                print('same hoise') 
                EventUserModel.objects.create_user(
                    username=username,
                    full_name=full_name,
                    phone_number=phone_number,
                    email=email,
                    password=confirm_password
                )
                return redirect("loginurl")
        else:
            print("both password are not matched")

    return render(req, 'sign_up.html')


def loginpage(req):
    if req.method == "POST":
        user_name = req.POST.get('user_name')
        password = req.POST.get('password')

        user = authenticate(req, username=user_name, password=password)
        if user:
            login(req, user)
        return redirect("baseurl") 
    return render(req, "log_in.html")
def logoutpage(req):
    return render(req)

def add_manager_page(req):
    return render(req,'addmanager.html')

def add_event_page(req):
    return render(req,'addevent.html')

