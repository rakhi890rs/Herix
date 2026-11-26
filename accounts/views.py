"""Views for registration, login, logout and the user profile."""
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, PasswordChangeView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import LoginForm, ProfileForm, RegisterForm, StyledPasswordChangeForm


def safe_next(request, fallback='profile'):
    """Return the ?next= address only if it points to this website."""
    target = request.POST.get('next') or request.GET.get('next')
    if target and url_has_allowed_host_and_scheme(target, {request.get_host()}, request.is_secure()):
        return target
    return fallback


def register(request):
    if request.user.is_authenticated:
        return redirect('profile')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()                     # password is hashed by Django
            login(request, user, backend='accounts.backends.EmailOrUsernameBackend')
            messages.success(request, f'Welcome to Bharat Heritage Hub, {user.first_name}! Your account has been created.')
            return redirect(safe_next(request))
        messages.error(request, 'Please correct the errors below.')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form, 'next': request.GET.get('next', '')})


class SignInView(LoginView):
    template_name = 'accounts/login.html'
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        response = super().form_valid(form)
        user = form.get_user()
        messages.success(self.request, f'Welcome back, {user.first_name or user.username}!')
        return response

    def form_invalid(self, form):
        messages.error(self.request, 'Login failed. Please check your details.')
        return super().form_invalid(form)


@require_POST            # logging out changes data, so it must be a POST (with CSRF token)
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out. See you again soon!')
    return redirect('home')


@login_required
def profile(request):
    context = {
        'reviews': request.user.heritage_reviews.select_related('festival', 'monument'),
        'suggestions': request.user.suggestions.all(),
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def profile_edit(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated.')
            return redirect('profile')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = ProfileForm(instance=request.user)
    return render(request, 'accounts/profile_edit.html', {'form': form})


class ChangePasswordView(PasswordChangeView):
    template_name = 'accounts/password_change.html'
    form_class = StyledPasswordChangeForm
    success_url = reverse_lazy('profile')

    def form_valid(self, form):
        messages.success(self.request, 'Your password has been changed.')
        return super().form_valid(form)    # keeps the user logged in
