from django.shortcuts import render, redirect, get_object_or_404
from django.db import models
from django.conf import settings
from .forms import CustomUserCreationForm
from django.contrib.auth.decorators import login_required
from .models import CustomUser, FriendRequest
from .forms import CustomUserChangeForm
from django.views.generic import UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy


class ProfileEditView(LoginRequiredMixin, UpdateView):
    """
    Handles displaying and processing the form to edit the user's profile.
    """
    model = CustomUser
    form_class = CustomUserChangeForm # Use the form we just created
    template_name = 'accounts/profile_edit.html'
    success_url = reverse_lazy('profile_view') # Redirect back to the profile page on success

    def get_object(self):
        """
        Ensures the user can only edit their OWN profile.
        """
        return self.request.user

def signup_view(request):
    if request.method == 'POST':
        # This is where we will process the form data (POST request)
        form = CustomUserCreationForm(request.POST) 
        if form.is_valid():
            form.save()
            return redirect('login_view') # Redirect to the login page after successful signup
    else:
        # This is for the initial page load (GET request)
        form = CustomUserCreationForm()

    return render(request, 'registration/signup.html', {'form': form})

@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html')

@login_required
def profile_edit_view(request):
    return render(request, 'accounts/profile_edit.html')

@login_required
def inbox_view(request):
    requests = FriendRequest.objects.filter(to_user=request.user)
    return render(request, 'accounts/inbox.html', {'requests' : requests})

@login_required
def send_friend_request(request, username):
    to_user = get_object_or_404(CustomUser, username=username)
    FriendRequest.objects.get_or_create(from_user=request.user, to_user=to_user)
    return redirect('friends_search')

@login_required
def accept_friend_request(request, request_id):
    friend_request = get_object_or_404(FriendRequest, id=request_id, to_user=request.user)

    request.user.friends.add(friend_request.from_user)
    
    friend_request.delete()

    return redirect('inbox')


@login_required
def decline_friend_request(request, request_id):
    friend_request = get_object_or_404(FriendRequest, id=request_id, to_user=request.user)
    friend_request.delete()

    return redirect('inbox')    

@login_required
def remove_friend(request, username):
    friend_to_remove = get_object_or_404(CustomUser, username=username)
    request.user.friends.remove(friend_to_remove)
    return redirect('friends_list_view')