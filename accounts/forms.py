from django.contrib.auth.forms import UserCreationForm

from .models import User


class RegisterForm(UserCreationForm):
    """Public sign-up creates members only; an admin assigns other roles."""

    class Meta:
        model = User
        fields = ('username', 'email')
