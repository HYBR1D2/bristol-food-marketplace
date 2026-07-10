from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, ProducerProfile, CustomerProfile


class ProducerRegistrationForm(UserCreationForm):
    business_name = forms.CharField(max_length=255)
    contact_name = forms.CharField(max_length=255)
    phone = forms.CharField(max_length=30)
    business_address = forms.CharField(widget=forms.Textarea)
    postcode = forms.CharField(max_length=20)

    class Meta:
        model = CustomUser
        fields = (
            "username",
            "email",
            "phone",
            "business_name",
            "contact_name",
            "business_address",
            "postcode",
            "password1",
            "password2",
        )

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = CustomUser.Role.PRODUCER
        user.phone = self.cleaned_data["phone"]

        if commit:
            user.save()
            ProducerProfile.objects.create(
                user=user,
                business_name=self.cleaned_data["business_name"],
                contact_name=self.cleaned_data["contact_name"],
                business_address=self.cleaned_data["business_address"],
                postcode=self.cleaned_data["postcode"],
            )

        return user


class CustomerRegistrationForm(UserCreationForm):
    full_name = forms.CharField(max_length=255)
    phone = forms.CharField(max_length=30)
    delivery_address = forms.CharField(widget=forms.Textarea)
    postcode = forms.CharField(max_length=20)
    accepted_terms = forms.BooleanField(required=True)

    class Meta:
        model = CustomUser
        fields = (
            "username",
            "email",
            "phone",
            "full_name",
            "delivery_address",
            "postcode",
            "accepted_terms",
            "password1",
            "password2",
        )

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = CustomUser.Role.CUSTOMER
        user.phone = self.cleaned_data["phone"]

        if commit:
            user.save()
            CustomerProfile.objects.create(
                user=user,
                full_name=self.cleaned_data["full_name"],
                delivery_address=self.cleaned_data["delivery_address"],
                postcode=self.cleaned_data["postcode"],
                accepted_terms=self.cleaned_data["accepted_terms"],
            )

        return user