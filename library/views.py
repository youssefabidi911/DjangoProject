from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Author, Book
from .forms import BookForm, AuthorForm


class BookListView(ListView):
    model = Book
    template_name = 'library/book_list.html'
    context_object_name = 'books'          # ✅ FIXED typo
    paginate_by = 10
    
    def get_queryset(self):
        queryset = super().get_queryset()  # ✅ FIXED typo (was get_query)
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(title__icontains=search)
        return queryset


class BookDetailView(DetailView):
    model = Book
    template_name = 'library/book_detail.html'
    context_object_name = 'book'
    
    
class BookCreateView(CreateView):
    model = Book
    template_name = 'library/book_form.html'
    form_class = BookForm
    success_url = reverse_lazy('book_list')
    

class BookUpdateView(UpdateView):
    model = Book
    template_name = 'library/book_form.html'
    form_class = BookForm
    success_url = reverse_lazy('book_list')
    
    
class BookDeleteView(DeleteView):
    model = Book
    template_name = 'library/book_confirm_delete.html'
    success_url = reverse_lazy('book_list')
    
    
class AuthorListView(ListView):
    model = Author
    template_name = 'library/author_list.html'
    context_object_name = 'authors'
    

class AuthorDetailView(DetailView):
    model = Author
    template_name = 'library/author_detail.html'
    context_object_name = 'author'
    
    
class AuthorCreateView(CreateView):
    model = Author
    template_name = 'library/author_form.html'
    form_class = AuthorForm
    success_url = reverse_lazy('author_list')
    

class AuthorUpdateView(UpdateView):
    model = Author
    template_name = 'library/author_form.html'
    form_class = AuthorForm
    success_url = reverse_lazy('author_list')
    
    
class AuthorDeleteView(DeleteView):
    model = Author
    template_name = 'library/author_confirm_delete.html'
    success_url = reverse_lazy('author_list')


def home(request):
    total_books = Book.objects.count()
    total_authors = Author.objects.count()
    recent_books = Book.objects.order_by('-created_at')[:5]
    return render(request, 'library/home.html', {
        'total_books': total_books,
        'total_authors': total_authors,
        'recent_books': recent_books,
    })