"""Registration, login and profile forms built on Django's auth forms."""
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm, UserCreationForm

User = get_user_model()


def add_bootstrap(form):
    """Give every field Bootstrap's form-control class."""
    for field in form.fields.values():
        field.widget.attrs.setdefault('class', 'form-control')


def split_full_name(full_name):
    first, _, last = full_name.strip().partition(' ')
    return first[:150], last.strip()[:150]


def clean_person_name(value):
    value = ' '.join(value.split())
    if len(value) < 2:
        raise forms.ValidationError('Please enter your full name (at least 2 characters).')
    if any(ch.isdigit() for ch in value):
        raise forms.ValidationError('Name should not contain numbers.')
    return value


class RegisterForm(UserCreationForm):
    full_name = forms.CharField(max_length=150, label='Full Name',
                                widget=forms.TextInput(attrs={'placeholder': 'e.g. Priya Sharma', 'autocomplete': 'name'}))
    email = forms.EmailField(label='Email',
                             widget=forms.EmailInput(attrs={'placeholder': 'you@example.com', 'autocomplete': 'email'}))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('full_name', 'username', 'email')

    field_order = ['full_name', 'username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_bootstrap(self)
        self.fields['username'].widget.attrs['placeholder'] = 'Choose a username'
        self.fields['username'].help_text = 'Letters, digits and @ . + - _ only.'

    def clean_full_name(self):
        return clean_person_name(self.cleaned_data['full_name'])

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError('This username is already taken. Please choose another one.')
        return username

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('An account with this email already exists. Try logging in instead.')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name, user.last_name = split_full_name(self.cleaned_data['full_name'])
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    error_messages = {
        'invalid_login': 'Incorrect username/email or password. Please try again.',
        'inactive': 'This account is inactive.',
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_bootstrap(self)
        self.fields['username'].label = 'Username or Email'
        self.fields['username'].widget.attrs.update(placeholder='Your username or email', autocomplete='username')
        self.fields['password'].widget.attrs.update(placeholder='Your password')


class ProfileForm(forms.ModelForm):
    full_name = forms.CharField(max_length=150, label='Full Name')

    class Meta:
        model = User
        fields = ('email',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'].required = True
        self.fields['full_name'].initial = self.instance.get_full_name()
        self.order_fields(['full_name', 'email'])
        add_bootstrap(self)

    def clean_full_name(self):
        return clean_person_name(self.cleaned_data['full_name'])

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email__iexact=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Another account already uses this email.')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name, user.last_name = split_full_name(self.cleaned_data['full_name'])
        if commit:
            user.save()
        return user


class StyledPasswordChangeForm(PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_bootstrap(self)
