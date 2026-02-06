# accounts/urls.py

from django.urls import path
from django.contrib.auth.views import *
from .views import *

# This list will hold all our authentication URLs (login, logout, signup)
urlpatterns = [

    path('signup/', signup_view, name='signup_view'),
    path('login/', LoginView.as_view(template_name='registration/login.html'), name='login_view'),
    path('logout/', LogoutView.as_view(), name='logout_view'),

    path('profile/', profile_view, name='profile_view'),
    path('profile/edit/', ProfileEditView.as_view(), name='profile_edit_view'),

    path('inbox/', inbox_view, name="inbox"),
    path('send-request/<str:username>/', send_friend_request, name='send_friend_request'),

    path('inbox/accept/<int:request_id>/', accept_friend_request, name='accept_request'),
    path('inbox/decline/<int:request_id>/', decline_friend_request, name='decline_request'),

    path('friends/remove/<str:username>/', remove_friend, name='remove_friend'),
]