from django.db import models

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Book(models.Model):
    title = models.CharField(max_length=200)
    published_year = models.IntegerField()
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def __str__(self):
        return self.title    
    
class Member(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class BorrowRecord(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE)   
    book = models.ForeignKey(Book, on_delete=models.CASCADE) 

    def __str__(self):
        return f"{self.member} - {self.book}"

    
