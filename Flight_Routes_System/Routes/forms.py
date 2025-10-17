from django.forms import ModelForm
from .models import AirportRoute
from django import forms

class AirportRouteForm(ModelForm):
    class Meta:
        model=AirportRoute
        fields=['airport_code','position','duration']
        labels={
            'duration':'duration in km'
        }


class SearchForm(forms.Form):
    POSITION_CHOICES=[('Right','Right'),
                      ('Left','Left')]
    position=forms.ChoiceField(choices=POSITION_CHOICES)
    nth_value=forms.IntegerField(label='Nth node',min_value=1)




class ShortestForm(forms.Form):
    POSITION_CHOICES=[('Right','Right'),
                      ('Left','Left')]
    position=forms.ChoiceField(choices=POSITION_CHOICES)
    from_airport=forms.CharField(max_length=20)
    to_airport = forms.CharField(max_length=20)
