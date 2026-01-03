from django.db import models
from django.conf import settings

# Create your models here.

class Book(models.Model):
    book_img = models.ImageField(
        upload_to='book_imgs/',
        blank=True, 
        null=True, 
        help_text="Upload the image of the book."
    )   

    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    genre = models.CharField(max_length=50, blank=True)
    total_pages = models.PositiveIntegerField(
        help_text="Total number of pages in the book."
        )
    isbn = models.CharField(
        max_length=13,
        blank=True,
        null=True,
        unique=True,
        help_text="ISBN-13 (optional)"
    )

    def __str__(self):
        return self.title
    

STATUS_CHOICES = [
    ('TO_READ', 'To Read'),
    ('READING', 'Reading'),
    ('FINISHED', 'Finished'),
]

class ReadingRecord(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='records'
    )

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='records'
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='TO_READ'
    )

    current_page = models.PositiveIntegerField(default=0)

    start_date = models.DateField(blank=True, null=True)
    finish_date = models.DateField(blank=True, null=True)
    rating = models.IntegerField(blank=True, null=True)
    review = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('user', 'book')
        ordering = ['-id']

    def __str__(self):
        return f"{self.username}'s record for {self.book.title} : {self.status}"