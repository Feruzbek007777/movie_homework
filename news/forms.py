from django import forms

from .models import News


class CommentForm(forms.Form):
    text = forms.CharField(max_length=500, label="Izoh", widget=forms.TextInput(
        attrs={
            "style": "width: 100%; border-radius: 20px; padding: 10px; margin: 10px;",
            "placeholder": "Izoh matni..."
        }
    ))


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        # fields = '__all__'
        # fields = ['title', 'description', 'image', 'video', 'published', 'category']
        exclude = ['views', 'author']
        labels = {
            "title": "ISMI",
            "description": "Matni"
        }
        widgets = {
            "title": forms.TextInput(attrs={
                "style": "width: 500px;",
                "placeholder": "Nomi",
            }),
            "description": forms.Textarea(attrs={
                "style": "width: 500px;",
                "placeholder": "Matni",
            }),
        }
