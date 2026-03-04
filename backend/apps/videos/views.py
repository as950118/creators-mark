from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import VideoGeneration
from .serializers import VideoGenerationSerializer, VideoGenerationCreateSerializer


class VideoGenerationViewSet(viewsets.ModelViewSet):
    """영상 생성 ViewSet"""
    
    queryset = VideoGeneration.objects.all()
    serializer_class = VideoGenerationSerializer
    
    def get_serializer_class(self):
        """액션에 따라 다른 시리얼라이저 사용"""
        if self.action == 'create':
            return VideoGenerationCreateSerializer
        return VideoGenerationSerializer
    
    def create(self, request, *args, **kwargs):
        """영상 생성 요청 처리"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # 영상 생성 객체 생성
        video_generation = serializer.save(status='pending')
        
        # TODO: 실제 AI 영상 생성 로직 구현
        # 현재는 비동기 처리 없이 즉시 완료 상태로 설정
        # video_generation.mark_as_completed()
        
        response_serializer = VideoGenerationSerializer(
            video_generation,
            context={'request': request}
        )
        return Response(
            response_serializer.data,
            status=status.HTTP_201_CREATED
        )
    
    @action(detail=True, methods=['get'])
    def status(self, request, pk=None):
        """영상 생성 상태 조회"""
        video_generation = get_object_or_404(VideoGeneration, pk=pk)
        serializer = self.get_serializer(video_generation)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def regenerate(self, request, pk=None):
        """영상 재생성"""
        video_generation = get_object_or_404(VideoGeneration, pk=pk)
        video_generation.status = 'pending'
        video_generation.error_message = None
        video_generation.save()
        
        # TODO: 실제 AI 영상 생성 로직 구현
        
        serializer = self.get_serializer(video_generation)
        return Response(serializer.data)
