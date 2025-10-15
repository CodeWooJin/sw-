
# Create your models here.

from django.db import models

class Patient(models.Model):
    pid = models.CharField(max_length=20, unique=True)
    age = models.PositiveIntegerField()
    bmi = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.pid
