"""Forms used on the website."""
from django import forms

from .models import Review, Suggestion


class SuggestionForm(forms.ModelForm):
    """ModelForm for the Contact & Suggestion page. Saves into the Suggestion table."""

    class Meta:
        model = Suggestion
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your full name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'you@example.com'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'What is your idea about?'}),
            'message': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 5,
                'placeholder': 'Share your suggestion for preserving Indian culture...',
            }),
        }

    # ---- Custom validation (clean_<fieldname> methods) ----
    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        if len(name) < 2:
            raise forms.ValidationError('Please enter at least 2 characters for your name.')
        if any(ch.isdigit() for ch in name):
            raise forms.ValidationError('Name should not contain numbers.')
        return name

    def clean_subject(self):
        subject = self.cleaned_data['subject'].strip()
        if len(subject) < 3:
            raise forms.ValidationError('Subject must be at least 3 characters long.')
        return subject

    def clean_message(self):
        message = self.cleaned_data['message'].strip()
        if len(message) < 10:
            raise forms.ValidationError('Message must be at least 10 characters long.')
        return message


class ReviewForm(forms.ModelForm):
    """Rating + comment form shown on festival and monument detail pages."""

    class Meta:
        model = Review
        fields = ['name', 'rating', 'comment']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your name'}),
            'rating': forms.RadioSelect(attrs={'class': 'rating-input'}),
            'comment': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 3,
                'placeholder': 'Share your experience or what you learnt (max 500 characters)',
            }),
        }
        labels = {'comment': 'Your review'}

    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        if len(name) < 2:
            raise forms.ValidationError('Please enter at least 2 characters for your name.')
        return name

    def clean_comment(self):
        comment = self.cleaned_data['comment'].strip()
        if len(comment) < 10:
            raise forms.ValidationError('Review must be at least 10 characters long.')
        return comment


class QuizForm(forms.Form):
    """
    A form whose fields are created at run time - one radio-button question
    per QuizQuestion object passed in. Every question must be answered.
    """

    def __init__(self, *args, questions=(), **kwargs):
        super().__init__(*args, **kwargs)
        for number, question in enumerate(questions, start=1):
            self.fields[f'q_{question.pk}'] = forms.ChoiceField(
                label=f'{number}. {question.question}',
                choices=question.options(),
                widget=forms.RadioSelect,
                error_messages={'required': 'Please choose an answer for this question.'},
            )
