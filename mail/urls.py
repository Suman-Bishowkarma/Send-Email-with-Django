# mail/urls.py
from django.contrib import admin
from django.urls import path
from message import views  # must match your app folder

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.send_mail_page),
]
