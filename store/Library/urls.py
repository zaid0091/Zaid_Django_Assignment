from . import views
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', views.book_list,),
    path('member/<int:member_id>/books/', views.member_borrowed_books),  #specific member k borrowed books show karne k liye
]    