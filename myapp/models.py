from django.db import models

# Create your models here.
class mst1(models.Model):
   name = models.CharField(max_length=122)
   phone = models.CharField(max_length=122)
   email = models.EmailField(max_length=122) 
   password = models.CharField(max_length=122) 

   def __str__(self):
      return self.name


class mstpost(models.Model):
   title = models.CharField(max_length=122)
   company = models.CharField(max_length=122)
   location = models.CharField(max_length=122) 
   job_type = models.CharField(max_length=122)
   experience = models.CharField(max_length=122)
   salary = models.CharField(max_length=122) 
   skills = models.CharField(max_length=122) 
   description = models.CharField(max_length=122)
   deadline = models.CharField(max_length=122) 
   email  = models.CharField(max_length=122)  

   def __str__(self):
      return self.title


class mstform(models.Model):
    name = models.CharField(max_length=122)
    phone = models.CharField(max_length=122)
    email = models.EmailField(max_length=122) 
    role = models.CharField(max_length=122) 

    def __str__(self):
        return self.name
    
   