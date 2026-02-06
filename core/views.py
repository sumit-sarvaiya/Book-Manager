from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Book, ReadingRecord
from accounts.models import CustomUser
from .forms import BookCreateForm, ReadingRecordForm
from django.db.models import Q

# Create your views here.
def home_view(request):
    return render(request, 'core/home.html')

# def library_view(request):
#     return render(request, 'core/library.html')

# def add_book_view(request):
#     return render(request, 'core/add_book.html')

# def friends_list_view(request):
#     return render(request, 'core/friends_list.html')

class BookCreateView(LoginRequiredMixin, CreateView):
    model = Book
    form_class = BookCreateForm
    template_name = 'core/add_book.html'
    success_url = reverse_lazy('library')

class BookListView(LoginRequiredMixin, ListView):
    model = Book
    template_name = 'core/library.html'
    context_object_name = 'books'
    ordering = ['title']

class BookDetailView(LoginRequiredMixin, DetailView):
    model = Book
    template_name = 'core/book_detail.html'
    context_object_name = 'book'
    pk_url_kwarg = 'pk'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        book = self.get_object()

        try:
            context['record'] = ReadingRecord.objects.get(user=self.request.user, book=book)
        except ReadingRecord.DoesNotExist:
            context['record'] = None

        return context 

class BookDeleteView(LoginRequiredMixin, DeleteView):
    model = Book
    template_name = 'core/book_confirm_delete.html'
    success_url = reverse_lazy('library')

class UserRecordListView(LoginRequiredMixin, ListView):
    model = ReadingRecord
    template_name = 'core/my_library.html'
    context_object_name = 'records'

    def get_queryset(self):
        queryset = ReadingRecord.objects.filter(user=self.request.user).select_related('book')
        status_filter = self.request.GET.get('status')
        if status_filter in ['READING', 'TO_READ', 'FINISHED']:
            queryset = queryset.filter(status=status_filter)
        return queryset


# --- 6. READING RECORD UPDATE/CREATE (FBV) ---
@login_required
def update_reading_record(request, pk):
    """Handles creating or updating a ReadingRecord for the logged-in user."""
    book = get_object_or_404(Book, pk=pk)
    
    # get_or_create is the key here: it fetches the record if it exists, or creates it.
    record, created = ReadingRecord.objects.get_or_create(
        user=request.user,
        book=book,
        defaults={'status': 'READING'} # Sets default status on creation
    )
    
    if request.method == 'POST':
        form = ReadingRecordForm(request.POST, instance=record) # Uses existing record instance
        if form.is_valid():
            form.save()
            return redirect('book_detail', pk=pk)
    else:
        form = ReadingRecordForm(instance=record) # Populates form with existing data
        
    return render(request, 'core/update_record.html', {
        'form': form, 
        'book': book
    })

# --- 7. FRIENDS LIST (Placeholder) ---
@login_required
def friends_list_view(request):
    user_friends = request.user.friends.all()
    return render(request, 'core/friends_list.html', {'friends': user_friends})

def friends_search_view(request):
    query = request.GET.get('q')
    if query:
        users = CustomUser.objects.filter(
            Q(username__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) 
        ).exclude(id=request.user.id)
    else:
        users = CustomUser.objects.none()
        
    return render(request, 'core/friends_search.html', {'users':users})

@login_required
def friend_profile_view(request, username):
    target_user = get_object_or_404(CustomUser, username=username)

    friend_records = ReadingRecord.objects.filter(user=target_user).select_related('book')

    return render(request, 'core/friend_profile.html', {
        'friend': target_user,
        'records': friend_records
    })