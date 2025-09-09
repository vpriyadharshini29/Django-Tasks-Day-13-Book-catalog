from django.shortcuts import render, redirect
from django.urls import reverse
from .models import Book
from .forms import BookForm

def home(request):
    return render(request, "home.html")

def book_list(request):
    books = Book.objects.order_by("title")
    return render(request, "books/book_list.html", {"books": books})

def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse("books:list"))
    else:
        form = BookForm()
    return render(request, "books/book_form.html", {"form": form})
