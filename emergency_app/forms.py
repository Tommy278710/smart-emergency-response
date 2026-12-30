

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password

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

    def clean_password(self):
        password = self.cleaned_data["password"]
        validate_password(password)
        return password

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

    def clean_lga(self):
        lga = self.cleaned_data["lga"]
        state = self.data.get("state")

        if state in NIGERIA_LOCATIONS and lga not in NIGERIA_LOCATIONS[state]:
            raise forms.ValidationError("Select a local government area in the chosen state.")

        return lga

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

    state = forms.ChoiceField(
        choices=[
            (state, state)
            for state in NIGERIA_LOCATIONS.keys()
        ]
    )

    latitude = forms.FloatField(
        required=False,
        min_value=-90,
        max_value=90
    )

    longitude = forms.FloatField(
        required=False,
        min_value=-180,
        max_value=180
    )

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

    def clean_lga(self):
        lga = self.cleaned_data["lga"]
        state = self.data.get("state")

        if state in NIGERIA_LOCATIONS and lga not in NIGERIA_LOCATIONS[state]:
            raise forms.ValidationError("Select a local government area in the chosen state.")

        return lga