from django.shortcuts import render, redirect
from .forms import AppointmentForm
from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import AppointmentForm, ReviewForm
from .models import Review, Hairstyle, Master

def book(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("success")
    else:
        form = AppointmentForm(initial={"service": request.GET.get("service")})
    return render(request, "appointments/book.html", {"form": form})


def success(request):
    return render(request, "appointments/success.html")

def reviews(request):
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Спасибо! Отзыв появится после проверки.")
            return redirect("reviews")
    else:
        form = ReviewForm()

    approved = Review.objects.filter(is_approved=True)
    return render(request, "appointments/reviews.html", {"form": form, "reviews": approved})

def home(request):
    current = request.GET.get("category")
    hairstyles = Hairstyle.objects.filter(is_active=True).select_related("service")
    if current:
        hairstyles = hairstyles.filter(category=current)

    return render(request, "appointments/home.html", {
        "hairstyles": hairstyles,
        "categories": Hairstyle.CATEGORY_CHOICES,
        "current": current,
    })

def master(request):
    masters = Master.objects.all()
    return render(request, "appointments/master.html", {"masters": masters})