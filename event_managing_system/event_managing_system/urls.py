from django.contrib import admin
from django.urls import path
from booking.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',basepage,name="baseurl"),
    path('addmanagerurl/',add_manager_page,name="addmanagerurl"),
    path('addeventurl/',add_event_page,name="addeventurl"),
    path('sign_up_page/',sign_up_page,name="signupurl"),
    path('logout/',logoutpage,name="logouturl"),
    path('login/',loginpage,name="loginurl"),
  
    
]
