"""Forms for the orders app: checkout shipping + payment details."""
from django import forms

from .models import PaymentMethod


class CheckoutForm(forms.Form):
    """Shipping address, contact details and payment method (mobile-optimized)."""

    full_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(
            attrs={
                "class": "form-control qm-input",
                "placeholder": "Full name",
                "autocomplete": "name",
            }
        ),
    )
    phone = forms.CharField(
        max_length=20,
        widget=forms.TextInput(
            attrs={
                "class": "form-control qm-input",
                "placeholder": "06 12 34 56 78",
                "inputmode": "tel",
                "autocomplete": "tel",
            }
        ),
    )
    city = forms.CharField(
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "form-control qm-input",
                "placeholder": "Casablanca, Rabat, Marrakech...",
                "autocomplete": "address-level2",
            }
        ),
    )
    address = forms.CharField(
        max_length=255,
        widget=forms.TextInput(
            attrs={
                "class": "form-control qm-input",
                "placeholder": "Street, building, apartment",
                "autocomplete": "street-address",
            }
        ),
    )
    postal_code = forms.CharField(
        max_length=10,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control qm-input",
                "placeholder": "Optional",
                "inputmode": "numeric",
            }
        ),
    )
    payment_method = forms.ChoiceField(
        choices=PaymentMethod.choices,
        initial=PaymentMethod.CASH_ON_DELIVERY,
        widget=forms.RadioSelect,
    )
    notes = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={
                "class": "form-control qm-input",
                "rows": 2,
                "placeholder": "Optional delivery instructions.",
            }
        ),
    )
