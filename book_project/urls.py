from django.contrib import admin
from django.urls import path, include
from . import views   # now it will work

urlpatterns = [
    path("admin/", admin.site.urls),
    path("books/", include("books.urls")),
    path("api/", include("books.api_urls")),
    path("", views.home, name="home"),
]
