from datetime import datetime, timedelta

from django import forms
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["service", "master", "date", "time", "client_name", "client_phone"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "time": forms.TimeInput(attrs={"type": "time"}),
        }

    def clean(self):
        cleaned = super().clean()
        service = cleaned.get("service")
        master = cleaned.get("master")
        date = cleaned.get("date")
        time = cleaned.get("time")

        if not (service and master and date and time):
            return cleaned

        if not master.services.filter(pk=service.pk).exists():
            raise forms.ValidationError(f"{master} не делает услугу «{service}».")

        new_start = datetime.combine(date, time)
        new_end = new_start + timedelta(minutes=service.duration_minutes)

        same_day = Appointment.objects.filter(master=master, date=date).exclude(status="cancelled")
        for appt in same_day:
            start = datetime.combine(appt.date, appt.time)
            end = start + timedelta(minutes=appt.service.duration_minutes)
            if new_start < end and start < new_end:
                raise forms.ValidationError(
                    f"{master} занят с {start:%H:%M} до {end:%H:%M}. Выберите другое время."
                )

        return cleaned