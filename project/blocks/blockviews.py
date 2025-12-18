import datetime
from django.db.models import Avg, F, ExpressionWrapper, fields
from django.shortcuts import render, redirect
from .blolckmodels import RoadBlock
from .forms import RoadBlockForm


def home(request):
    roadblocks = RoadBlock.objects.all()
    return render(request, 'blocks/home.html', {'roadblocks': roadblocks})
def map_view(request):
    roadblocks = RoadBlock.objects.all()
    return render(request, 'blocks/map.html', {'roadblocks': roadblocks})

def add_block(request):
    avg_duration = None

    # Calculate average duration of previous blocks (in days)
    previous_blocks = RoadBlock.objects.exclude(end_date__isnull=True)
    if previous_blocks.exists():
        avg_duration = previous_blocks.annotate(
            duration=ExpressionWrapper(
                F('end_date') - F('start_date'),
                output_field=fields.DurationField()
            )
        ).aggregate(avg_days=Avg('duration'))['avg_days']

    if request.method == 'POST':
        form = RoadBlockForm(request.POST)
        if form.is_valid():
            block = form.save(commit=False)

            # Auto-suggest end date if not filled
            if not block.end_date and avg_duration:
                block.end_date = block.start_date + avg_duration
            block.save()
            return redirect('home')
    else:
        form = RoadBlockForm()

    return render(request, 'blocks/add_block.html', {'form': form, 'avg_duration': avg_duration})

