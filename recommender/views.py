from django.shortcuts import render
from .forms import RecommendationForm

def home(request):
    recommendation = None

    if request.method == 'POST':
        form = RecommendationForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            interest = form.cleaned_data['interest']
            hours = form.cleaned_data['study_hours']

            if interest == 'web':
                recommendation = f"{name}, start with HTML, CSS, JavaScript, then React."
            elif interest == 'data':
                recommendation = f"{name}, begin with Python, Pandas, and then explore Machine Learning."
            elif interest == 'cloud':
                recommendation = f"{name}, start with AWS/GCP basics and learn about compute, storage, and deployment."
            elif interest == 'ai':
                recommendation = f"{name}, start with Python, math, ML basics, then go for Deep Learning."
    else:
        form = RecommendationForm()

    return render(request, 'recommender/home.html', {'form': form, 'recommendation': recommendation})
