from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "category",
            "name",
            "description",
            "price",
            "unit",
            "stock_quantity",
            "availability_status",
            "season_start",
            "season_end",
            "harvest_date",
            "best_before_date",
            "organic_certified",
            "allergens",
            "allergen_notes",
            "farm_origin",
            "image",
            "is_surplus",
            "surplus_discount_percentage",
        ]

        widgets = {
            "harvest_date": forms.DateInput(attrs={"type": "date"}),
            "best_before_date": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 4}),
            "allergen_notes": forms.Textarea(attrs={"rows": 3}),
        }