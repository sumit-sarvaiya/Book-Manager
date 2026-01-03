from django import forms
from .models import Book, ReadingRecord

class BookCreateForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ('book_img', 'title', 'author', 'genre', 'total_pages', 'isbn')

class ReadingRecordForm(forms.ModelForm):
    class Meta:
        model = ReadingRecord
        fields = ('status', 'current_page', 'start_date', 'finish_date', 'rating', 'review')
        widgets = {
            'start_date' : forms.DateInput(attrs={'type': 'date'}),
            'finish_date' : forms.DateInput(attrs={'type': 'date'}),
        }