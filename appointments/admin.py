from django.contrib import admin
from .models import Service, Master, Appointment
from .models import Service, Master, Appointment, Review
from .models import Service, Master, Appointment, Review, Hairstyle


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "duration_minutes")


@admin.register(Master)
class MasterAdmin(admin.ModelAdmin):
    list_display = ("name",)
    filter_horizontal = ("services",)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("client_name", "client_phone", "service", "master", "date", "time", "status")
    list_filter = ("status", "date", "master")
    list_editable = ("status",)

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("name", "rating", "text", "is_approved", "created_at")
    list_filter = ("is_approved", "rating")
    list_editable = ("is_approved",)

@admin.register(Hairstyle)
class HairstyleAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "service", "is_active")
    list_filter = ("category", "is_active")
    list_editable = ("is_active",)