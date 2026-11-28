from django import forms
from .models import Blog
from .models import Region

class AddressForm(forms.Form):
    # country = CountryField().formfield()
    region = forms.ChoiceField(choices=[])

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['region'].choices = [("", "Выберите страну сначала")]



class BlogForum(forms.Form):
    comment = forms.CharField(widget=forms.TextInput(attrs={'class' : 'formas', 'placeholder' : 'comment'}))

    class Meta:
        model = Blog
        fields = ['comment',]