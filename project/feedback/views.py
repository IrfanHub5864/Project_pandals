from django.shortcuts import render, redirect
from .feedbackmodels import Feedback
from .forms import FeedbackForm

def feedback_view(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('feedback')  # refresh the same page after submit
    else:
        form = FeedbackForm()

    feedbacks = Feedback.objects.order_by('-submitted_at')  # latest first
    return render(request, 'feedback/feedback.html', {'form': form, 'feedbacks': feedbacks})
