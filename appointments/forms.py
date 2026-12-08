from datetime import datetime, timedelta

from django import forms
from .models import Appointment
from .models import Appointment, Review


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["service", "master", "date", "time", "client_name", "client_phone"]
        labels = {
            "service": "Услуга",
            "master": "Мастер",
            "date": "Дата",
            "time": "Время",
            "client_name": "Ваше имя",
            "client_phone": "Телефон",
        }
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "time": forms.TimeInput(attrs={"type": "time"}),
            "client_phone": forms.TextInput(attrs={"type": "tel", "placeholder": "+7 700 000 00 00"}),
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

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["name", "rating", "text"]
        labels = {"name": "Ваше имя", "rating": "Оценка", "text": "Отзыв"}
        widgets = {
            "text": forms.Textarea(attrs={"rows": 4, "placeholder": "Расскажите, как всё прошло"}),
        }