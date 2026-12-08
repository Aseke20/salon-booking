from django.contrib import admin
from .models import Service, Master, Appointment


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