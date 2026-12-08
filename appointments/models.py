from django.db import models


class Service(models.Model):
    name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    duration_minutes = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Master(models.Model):
    name = models.CharField(max_length=100)
    services = models.ManyToManyField(Service)
    phone = models.CharField(max_length=20)
    description = models.TextField(blank=True)
    photo = models.ImageField(upload_to="mastera/",blank=True)

    def __str__(self):
        return self.name


class Appointment(models.Model):
    STATUS_CHOICES = [
        ("new", "Новая"),
        ("confirmed", "Подтверждена"),
        ("done", "Выполнена"),
        ("cancelled", "Отменена"),
    ]

    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    master = models.ForeignKey(Master, on_delete=models.CASCADE)
    client_name = models.CharField(max_length=100)
    client_phone = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.client_name} — {self.date} {self.time}"
    def __str__(self):
        return f"{self.client_name} — {self.date} {self.time}"

class Review(models.Model):
    RATING_CHOICES = [(i, "★" * i) for i in range(1, 6)]

    name = models.CharField(max_length=100)
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES, default=5)
    text = models.TextField(max_length=1000)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.rating}★"

class Hairstyle(models.Model):
    CATEGORY_CHOICES = [
        ("women", "Женские"),
        ("men", "Мужские"),
        ("kids", "Детские"),
        ("coloring", "Окрашивание"),
    ]

    title = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    photo = models.ImageField(upload_to="hairstyles/")
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title