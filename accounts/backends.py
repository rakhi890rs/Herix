"""
Custom authentication backend: lets users log in with their USERNAME or their EMAIL.
Registered in settings.py -> AUTHENTICATION_BACKENDS.
Passwords are still checked with Django's secure hashing (check_password).
"""
from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.db.models import Q

UserModel = get_user_model()


class EmailOrUsernameBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None:
            username = kwargs.get(UserModel.USERNAME_FIELD)
        if not username or password is None:
            return None
        username = username.strip()
        user = (UserModel._default_manager
                .filter(Q(username__iexact=username) | Q(email__iexact=username))
                .order_by('id').first())
        if user is None:
            # Run the password hasher anyway, so the response time does not
            # reveal whether the account exists.
            UserModel().set_password(password)
            return None
        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
