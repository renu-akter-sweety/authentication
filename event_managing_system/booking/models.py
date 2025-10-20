from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class EventUserModel(AbstractUser):
    full_name=models.CharField(null=True, max_length=50)
    phone_number=models.CharField(null=True, max_length=15)
    def __str__(self):
        return self.username
    
class EventManagerModel(models.Model):
    manager_name=models.CharField(null=True, max_length=50)
    phone=models.CharField(null=True, max_length=15)
    email=models.EmailField(null=True, max_length=254)
    profile_image =models.ImageField( upload_to='media/profile',null=True)
    def __str__(self):
        return self.manager_name 
    
    
class EventModel(models.Model):
    EVENT_TYPE=[
        ('Conference','Conference'),
        ('Concert','Concert'),
        ('Wedding','Wedding'),
    ]
    STATUS=[
        ('NotStarted','NotStarted'),
        ('Completed','Completed'),
        ('InProgress','InProgress'),
    ]
    
    event_title=models.CharField(choices=EVENT_TYPE, max_length=500)
    event_type= models.CharField(max_length=100,  null=True)
    event_description=models.TextField(null=True)
    event_date=models.DateField(null=True)
    status=models.TextField(choices=STATUS, null=True)
    event_manager=models.ForeignKey(EventManagerModel, on_delete=models.CASCADE,null=True)
    created_by=models.ForeignKey(EventUserModel, on_delete=models.CASCADE,null=True)
    created_at=models.DateField(auto_now_add=True,null=True)
    def __str__(self):
        return self.event_type
   