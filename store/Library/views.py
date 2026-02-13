from django.shortcuts import get_object_or_404, render
from .models import Author, Book, Member, BorrowRecord

# Create your views here.

def book_list(request):
    books = Book.objects.all()
    context = {
        'books': books
        }
    
    return render(request, 'book_list.html', context)


def member_borrowed_books(request, member_id):
    member = Member.objects.filter(id=member_id).first()

    borrowed_books = []
    if member:
        for record in BorrowRecord.objects.all():
            if record.member.id == member.id:
                borrowed_books.append(record.book)

    context = {
        'member': member,
        'books': borrowed_books
    }
    return render(request, 'member_books.html', context)
    