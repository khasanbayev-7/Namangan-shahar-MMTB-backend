from django.contrib import admin
from .models import News, SiteSettings

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)
    # RichTextUploadingField avtomatik CKEditor widgetini ko'rsatadi

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    pass