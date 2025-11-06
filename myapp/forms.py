from django import forms
from .models import Enquiry

PRODUCT_CHOICES = [
    ('Nitrile Gloves', 'Nitrile Gloves'),
    ('Latex Gloves', 'Latex Gloves'),
    ('Surgical Mask', 'Surgical Mask'),
    ('Test Tubes', 'Test Tubes'),
    ('Microscope Slides', 'Microscope Slides'),
    ('Petri Dish', 'Petri Dish'),
    ('Cotton Wool Balls', 'Cotton Wool Balls'),
    ('Foam Adhesive Dressing', 'Foam Adhesive Dressing'),
    ('Silicone Gel Sheets', 'Silicone Gel Sheets'),
    ('Specimen Container', 'Specimen Container'),
    ('Hydrogel Wound Gels', 'Hydrogel Wound Gels'),
    ('Nebulizer', 'Nebulizer'),
    ('Blood Pressure Monitor', 'Blood Pressure Monitor'),
    ('Oximeter', 'Oximeter'),
    ('Thermometer', 'Thermometer'),
    ('Needle Holder', 'Needle Holder'),
    ('Sterilization Pouch', 'Sterilization Pouch'),
]

class EnquiryForm(forms.ModelForm):
    products = forms.MultipleChoiceField(
        choices=PRODUCT_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    
    class Meta:
        model = Enquiry
        fields = ['name', 'mobile_number', 'email', 'subject', 'products', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
        }
