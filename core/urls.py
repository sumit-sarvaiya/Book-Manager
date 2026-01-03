from django.urls import path
from .views import *

urlpatterns = [

    path('', home_view, name='home_view'),
    path('library/', BookListView.as_view(), name='library'),
    path('book/add/', BookCreateView.as_view(), name='add_book_view'),

    # Use PK for Detail/Delete/Update views
    path('book/<int:pk>/', BookDetailView.as_view(), name='book_detail'), 
    path('book/<int:pk>/delete/', BookDeleteView.as_view(), name='book_delete'), 
    
    # FBV for Record Update (named 'pk' to match DetailView)
    path('book/<int:pk>/update_record/', update_reading_record, name='update_record'),

    path('friends/', friends_list_view, name='friends_list_view'),
    path('friends/search/', friends_search_view, name='friends_search'),
    path('friends/<str:username>/', friend_profile_view, name='friend_profile'),

    path('my_library/', UserRecordListView.as_view(), name='my_library'),
]