from django.contrib import admin
from .models import VideoGeneration


@admin.register(VideoGeneration)
class VideoGenerationAdmin(admin.ModelAdmin):
    list_display = ['id', 'status', 'template_prompt', 'created_at', 'completed_at']
    list_filter = ['status', 'created_at']
    search_fields = ['template_prompt', 'custom_prompt']
    readonly_fields = ['created_at', 'updated_at', 'completed_at']
    
    fieldsets = (
        ('이미지 정보', {
            'fields': ('image',)
        }),
        ('프롬프트', {
            'fields': ('template_prompt', 'custom_prompt')
        }),
        ('생성된 영상', {
            'fields': ('generated_video',)
        }),
        ('상태', {
            'fields': ('status', 'error_message')
        }),
        ('타임스탬프', {
            'fields': ('created_at', 'updated_at', 'completed_at')
        }),
    )
