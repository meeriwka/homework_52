from django.contrib import admin
from webapp.models import Task

# Register your models here.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'description', 'deadline', 'status')
    list_filter = ['status', 'description']
    search_fields = ['description', 'deadline']




