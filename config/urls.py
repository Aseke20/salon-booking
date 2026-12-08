from django.contrib import admin
from django.urls import path
from appointments import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.book, name="book"),
    path("success/", views.success, name="success"),
]