from django.contrib import admin

# Register your models here.

from .models import Job
@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'doc_attachment', 'created_at')