from django import forms 
from .models import Author, Book

class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields=['first_name', 'last_name', 'email', 'birth_date', 'biography' ]
        widgets={
            'birth_date':forms.DateInput(attrs={'type': 'date'}),
            'biography':forms.Textarea(attrs={'rows': 4}),
        }
        
class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields=['title', 'author', 'isbn', 'publication_year', 'price', 'description' ]
        widgets={
            'description':forms.Textarea(attrs={'rows': 4}),
            'publication_year':forms.NumberInput(attrs={'min': 1800, 'max':2026}),
        }