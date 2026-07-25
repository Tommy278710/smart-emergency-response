

from django import forms
from django.contrib.auth.models import User

from .models import UserProfile, EmergencyReport
from .nigeria_locations import NIGERIA_LOCATIONS


class RegisterForm(forms.ModelForm):

    username = forms.CharField(
        max_length=150
    )

    email = forms.EmailField()

    password = forms.CharField(
        widget=forms.PasswordInput()
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput()
    )

    state = forms.ChoiceField(
        choices=[
            (state, state)
            for state in NIGERIA_LOCATIONS.keys()
        ]
    )

    lga = forms.CharField()

    class Meta:

        model = UserProfile

        fields = [
            "full_name",
            "username",
            "email",
            "phone_number",
            "state",
            "lga",
            "password",
            "confirm_password"
        ]

    def clean_username(self):

        username = self.cleaned_data["username"]

        if User.objects.filter(
            username=username
        ).exists():

            raise forms.ValidationError(
                "This username is already taken."
            )

        return username

    def clean_email(self):

        email = self.cleaned_data["email"]

        if User.objects.filter(
            email=email
        ).exists():

            raise forms.ValidationError(
                "This email is already registered."
            )

        return email

    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get(
            "password"
        )

        confirm_password = cleaned_data.get(
            "confirm_password"
        )

        if password and confirm_password:

            if password != confirm_password:

                raise forms.ValidationError(
                    "Passwords do not match."
                )

        return cleaned_data


class EmergencyReportForm(forms.ModelForm):

    class Meta:

        model = EmergencyReport

        fields = [
            "emergency_type",
            "description",
            "state",
            "lga",
            "address",
            "severity"
        ]