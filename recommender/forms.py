from django import forms

class RecommendationForm(forms.Form):
    name = forms.CharField(label='Your Name', max_length=100)
    interest = forms.ChoiceField(label='Your Interest', choices=[
        ('web', 'Web Development'),
        ('data', 'Data Science'),
        ('cloud', 'Cloud Computing'),
        ('ai', 'Artificial Intelligence'),
    ])
    study_hours = forms.IntegerField(label='Hours you can study per day')
