from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Software

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Software)
class SoftwareAdmin(admin.ModelAdmin):
    list_display = ['name', 'developer', 'price', 'software_type', 'image_preview']
    list_filter = ['software_type', 'category', 'is_featured']
    search_fields = ['name', 'developer']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at', 'image_preview']
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'slug', 'description', 'short_description', 'price', 'image')
        }),
        ('Классификация', {
            'fields': ('category', 'software_type', 'is_featured')
        }),
        ('Детали ПО', {
            'fields': ('developer', 'version', 'release_date', 'system_requirements')
        }),
    )
    
    def image_preview(self, obj):
        if obj.image:
            try:
                return format_html('<img src="{}" width="50" height="50" style="object-fit:cover;border-radius:5px;">', obj.image.url)
            except:
                return "Ошибка загрузки"
        return "—"
    image_preview.short_description = "Превью"