from rest_framework import serializers
from .models import VideoGeneration


class VideoGenerationSerializer(serializers.ModelSerializer):
    """영상 생성 시리얼라이저"""
    
    image_url = serializers.SerializerMethodField()
    video_url = serializers.SerializerMethodField()
    
    class Meta:
        model = VideoGeneration
        fields = [
            'id',
            'image',
            'image_url',
            'template_prompt',
            'custom_prompt',
            'generated_video',
            'video_url',
            'status',
            'error_message',
            'created_at',
            'updated_at',
            'completed_at',
        ]
        read_only_fields = [
            'id',
            'status',
            'error_message',
            'created_at',
            'updated_at',
            'completed_at',
        ]
    
    def get_image_url(self, obj):
        """이미지 URL 반환"""
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None
    
    def get_video_url(self, obj):
        """영상 URL 반환"""
        if obj.generated_video:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.generated_video.url)
            return obj.generated_video.url
        return None


class VideoGenerationCreateSerializer(serializers.ModelSerializer):
    """영상 생성 요청 시리얼라이저"""
    
    class Meta:
        model = VideoGeneration
        fields = [
            'image',
            'template_prompt',
            'custom_prompt',
        ]
