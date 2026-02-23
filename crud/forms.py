from django import forms
from .models import BlogPost

class blogForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'content', 'author', 'created_on']
        widgets={
            'title': forms.TextInput(attrs={'class':'form-control'}),
            'content': forms.TextInput(attrs={'class':'form-control'}),
            'author': forms.Select(attrs={'class':'form-control'}),
            'created_on': forms.TextInput(attrs={'class':'form-control','type':'date'}),
        }