from django import forms
from .blolckmodels import RoadBlock

class RoadBlockForm(forms.ModelForm):
    class Meta:
        model = RoadBlock
        fields = ['location_name', 'latitude', 'longitude', 'start_date', 'end_date', 'vehicle_allowed', 'is_active']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }
