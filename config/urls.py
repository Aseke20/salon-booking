from django.contrib import admin
from django.urls import path
from appointments import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("book/", views.book, name="book"),
    path("success/", views.success, name="success"),
    path("masters/", views.master, name="master"),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)