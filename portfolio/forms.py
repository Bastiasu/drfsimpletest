from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=120, widget=forms.TextInput(attrs={'class':'form-control','placeholder':'Tu nombre'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class':'form-control','placeholder':'Tu correo'}))
    message = forms.CharField(widget=forms.Textarea(attrs={'class':'form-control','placeholder':'Tu mensaje','rows':5}))
