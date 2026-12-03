from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    # Honeypot: hidden from humans; bots tend to fill it in.
    website = forms.CharField(required=False, label="Leave this empty",
                              widget=forms.TextInput(attrs={"tabindex": "-1", "autocomplete": "off"}))

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your full name", "autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com", "autocomplete": "email"}),
            "subject": forms.TextInput(attrs={"placeholder": "What is this about?"}),
            "message": forms.Textarea(attrs={"placeholder": "Write your message...", "rows": 5}),
        }

    def clean_name(self):
        v = self.cleaned_data["name"].strip()
        if len(v) < 2:
            raise forms.ValidationError("Please enter your full name.")
        return v

    def clean_subject(self):
        v = self.cleaned_data["subject"].strip()
        if len(v) < 3:
            raise forms.ValidationError("Please enter a subject (at least 3 characters).")
        return v

    def clean_message(self):
        v = self.cleaned_data["message"].strip()
        if len(v) < 10:
            raise forms.ValidationError("Your message should be at least 10 characters long.")
        return v
