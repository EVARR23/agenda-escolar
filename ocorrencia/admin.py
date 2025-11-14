from django.contrib import admin
from .models import Professor_Ausente

@admin.register(Professor_Ausente)
class Professor_AusenteAdmin(admin.ModelAdmin):
    list_display = ('data',)
    list_filter = ('data',)
