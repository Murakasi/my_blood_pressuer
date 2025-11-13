from django.contrib import admin
from mysite.models import MyNote, TimeOfDay

# Register your models here.

@admin.register(MyNote)
class MyNoteAdmin(admin.ModelAdmin):
    list_display = ['systolic_pressure', 'diastolic_pressure', 'pulse_rate', 'time_of_day', 'checkin_date','created_at', 'updated_at']
    list_per_page = 20
    list_filter = ['systolic_pressure', "diastolic_pressure", 'pulse_rate', 'created_at']
    search_fields = ['created_at', 'checkin_date']
    ordering = ['-created_at']
    
    
@admin.register(TimeOfDay)
class TimeOfDayAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug']
    prepopulated_fields = {'slug': ('title',)}
    list_display_links = ['title']

    