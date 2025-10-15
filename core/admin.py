# Register your models here.
from django.contrib import admin
from .models import Patient   # ← YourModel 대신 실제 모델명

admin.site.register(Patient)