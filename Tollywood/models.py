from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Employee(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    location = models.CharField(max_length=30)
    mobile = models.BigIntegerField()
    salary = models.BigIntegerField()
    company_name = models.CharField(max_length=45)

    def __str__ (self):
        return f'{self.name} from {self.location}'
    
class Student(models.Model):
    name = models.CharField(max_length=30)
    age = models.IntegerField()
    location = models.CharField(max_length=30)
    mobile = models.BigIntegerField(unique=True)
    
    

    def __str__ (self):
        return f'{self.name} from {self.location}'

class trainer(models.Model):
   role = models.CharField(max_length=30)
   salary=models.BigIntegerField()
   location=models.CharField(max_length=15)
   mobile=models.BigIntegerField()
   age=models.IntegerField()
   uid = models.OneToOneField(User, on_delete=models.CASCADE, null=True)

   def _str_(self):
      return f'{self.role}  from {self.location}'
    
class Series(models.Model):
    name= models.CharField(max_length=30)
    image = models.ImageField(upload_to="Series/media")
    videos = models.FileField(upload_to="Series/media")
    

