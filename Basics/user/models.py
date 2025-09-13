from django.db import models

class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    profile_pic = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    file = models.FileField(upload_to='user_files/', null=True, blank=True)
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.username
