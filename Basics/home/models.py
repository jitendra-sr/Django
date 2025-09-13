from django.db import models

# Create your models here.

# Student schema
# We have to do migrations after creating or changing models and register the model into database
class Student(models.Model):
    # id=models.AutoField(primary_key=True) # automatically created field
    name=models.CharField(max_length=100)
    age=models.IntegerField(default=18)
    email=models.EmailField(unique=True)
    address=models.TextField(max_length=500)

    def __str__(self):
        return self.name
    # here we dont need to do migrations because we have not created or changed any model

# for more details visit: https://docs.djangoproject.com/en/5.2/topics/migrations/
