from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    Role_choices = [
        ('patient', 'Patient'),
        ('doctor', 'Doctor')
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=Role_choices)
    phone = models.CharField(max_length=20, blank=True)
    profile_image = models.ImageField(upload_to='profiles/')
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username