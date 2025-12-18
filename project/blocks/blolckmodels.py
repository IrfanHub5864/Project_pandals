from django.db import models
from datetime import timedelta
from django.db.models import Avg
class RoadBlock(models.Model):
    location_name = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    vehicle_allowed = models.CharField(
        max_length=50,
        choices=[
            ('none', 'No vehicles allowed'),
            ('2wheeler', 'Only 2-wheelers'),
            ('3wheeler', 'Only 3-wheelers'),
            ('4wheeler', 'Only 4-wheelers'),
            ('pedestrian', 'Pedestrians only'),
        ]
    )
    is_active = models.BooleanField(default=True)
    def save(self, *args, **kwargs):
        # AI logic: Predict end date if not provided
        if not self.end_date:
            similar_blocks = RoadBlock.objects.filter(location_name__icontains=self.location_name)
            if similar_blocks.exists():
                avg_duration = similar_blocks.annotate(
                    duration=models.F('end_date') - models.F('start_date')
                ).aggregate(Avg('duration'))['duration__avg']
                if avg_duration:
                    self.end_date = self.start_date + avg_duration
            else:
                # Default assumption: block lasts 3 days if no data found
                self.end_date = self.start_date + timedelta(days=3)

        super().save(*args, **kwargs)
    def __str__(self):
        return f"{self.location_name} ({self.vehicle_allowed})"
