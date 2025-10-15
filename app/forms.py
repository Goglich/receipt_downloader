from django import forms

class PackageForm(forms.Form):
    package_name = forms.CharField(
        label="",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'xxxxxxxx.cms'})
    )