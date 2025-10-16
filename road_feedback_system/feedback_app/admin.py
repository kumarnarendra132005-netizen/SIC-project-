from django.contrib import admin
from .models import Feedback  # ✅ only here
from django.utils.html import format_html

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('name', 'road', 'condition', 'description', 'image_tag', 'submitted_at')
    list_filter = ('submitted_at', 'condition', 'road')
    search_fields = ('name', 'road', 'description')

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:60px; height:60px; object-fit:cover;" />', obj.image.url)
        return "-"
    image_tag.short_description = 'Image'
