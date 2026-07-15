from django import forms


class OrderForm(forms.Form):
    full_name = forms.CharField(max_length=120)
    email = forms.EmailField()
    address = forms.CharField(widget=forms.Textarea)
