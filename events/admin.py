from django.contrib import admin
from .models import Event, Registration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'date', 'time', 'capacity')
    list_filter = ('category', 'date')
    search_fields = ('title', 'location')

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'event', 'registered_at')
    list_filter = ('event', 'department')
    search_fields = ('name', 'college_id', 'user__username', 'event__title')
