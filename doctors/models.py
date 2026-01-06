from django.db import models
from django.contrib.auth.models import User

class Availability(models.Model):
    doctor = models.ForeignKey(User, on_delete=models.CASCADE)
    day = models.CharField(max_length=20)
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.doctor.username} - {self.day}"

