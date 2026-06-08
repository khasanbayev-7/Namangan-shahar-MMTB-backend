from django.contrib import admin
from .models import News, NewsImage, SiteSettings


class NewsImageInline(admin.TabularInline):
    model  = NewsImage
    extra  = 3          # 3 ta bo'sh qator ko'rsatadi
    fields = ['image', 'order']


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display  = ('title', 'created_at')
    search_fields = ('title',)
    inlines       = [NewsImageInline]


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    pass