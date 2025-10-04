from django.contrib import admin
from .models import Note
# Register your models here.

admin.site.register(Note)

class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'updated_at', 'created_at')
    search_fields = ('title', 'body')
    list_per_page = 20