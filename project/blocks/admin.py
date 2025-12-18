from django.contrib import admin
from .blolckmodels import RoadBlock

@admin.register(RoadBlock)
class RoadBlockAdmin(admin.ModelAdmin):
    list_display = ('location_name', 'start_date', 'end_date', 'vehicle_allowed', 'is_active')
    list_filter = ('vehicle_allowed', 'is_active', 'start_date')
    search_fields = ('location_name',)
