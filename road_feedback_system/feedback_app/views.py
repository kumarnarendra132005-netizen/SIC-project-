from django.shortcuts import render, redirect
from .models import Feedback

def home(request):
    return render(request, 'feedback_app/home.html')

def feedback_form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        road = request.POST.get('road')
        condition = request.POST.get('condition')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        feedback = Feedback(
            name=name,
            road=road,
            condition=condition,
            description=description,
            image=image
        )
        feedback.save()
        return redirect('thank_you')

    return render(request, 'feedback_app/feedback_form.html')

def thank_you(request):
    return render(request, 'feedback_app/thank_you.html')


def recent_feedbacks(request):
    latest_feedbacks = Feedback.objects.order_by('-submitted_at')[:8]  # latest 8
    return render(request, 'feedback_app/recent_feedbacks.html', {'feedbacks': latest_feedbacks})

