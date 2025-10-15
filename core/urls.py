# core/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),     # 템플릿 쓰는 경우
    path("ping/", views.ping) # 간단 확인용
]
