from django.db import models
from django.utils import timezone


class VideoGeneration(models.Model):
    """AI 영상 생성 이력을 관리하는 모델"""
    
    STATUS_CHOICES = [
        ('pending', '대기 중'),
        ('processing', '처리 중'),
        ('completed', '완료'),
        ('failed', '실패'),
    ]
    
    # 이미지 정보
    image = models.ImageField(upload_to='uploads/images/', verbose_name='업로드 이미지')
    
    # 템플릿 프롬프트
    template_prompt = models.CharField(max_length=500, verbose_name='템플릿 프롬프트')
    custom_prompt = models.TextField(blank=True, null=True, verbose_name='사용자 커스텀 프롬프트')
    
    # 생성된 영상
    generated_video = models.FileField(
        upload_to='generated/videos/',
        blank=True,
        null=True,
        verbose_name='생성된 영상'
    )
    
    # 상태 및 메타데이터
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name='상태'
    )
    error_message = models.TextField(blank=True, null=True, verbose_name='에러 메시지')
    
    # 타임스탬프
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='생성일시')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일시')
    completed_at = models.DateTimeField(blank=True, null=True, verbose_name='완료일시')
    
    class Meta:
        verbose_name = '영상 생성'
        verbose_name_plural = '영상 생성'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Video Generation #{self.id} - {self.status}"
    
    def mark_as_completed(self):
        """생성 완료 처리"""
        self.status = 'completed'
        self.completed_at = timezone.now()
        self.save()
    
    def mark_as_failed(self, error_message=''):
        """생성 실패 처리"""
        self.status = 'failed'
        self.error_message = error_message
        self.save()
