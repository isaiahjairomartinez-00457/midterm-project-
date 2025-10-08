from django.db import models
from django.utils import timezone
from datetime import time, timedelta

class AutomationTask(models.Model):
    TASK_TYPES = [
        ('unmotivational_daily', 'Daily Unmotivational Quotes'),
        ('zodiac_daily', 'Daily Zodiac Updates'),
        ('qr_cleanup', 'QR Code Cleanup'),
        ('cipher_rotation', 'Cipher Key Rotation'),
    ]
    
    name = models.CharField(max_length=100)
    task_type = models.CharField(max_length=50, choices=TASK_TYPES)
    is_active = models.BooleanField(default=True)
    schedule_time = models.TimeField(default=time(9, 0))
    last_run = models.DateTimeField(null=True, blank=True)
    next_run = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.task_type})"

class QuoteHistory(models.Model):
    quote_text = models.TextField()
    qr_code_path = models.CharField(max_length=255)
    generated_at = models.DateTimeField(auto_now_add=True)
    task = models.ForeignKey(AutomationTask, on_delete=models.CASCADE, null=True, blank=True)
    is_automated = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-generated_at']
    
    def __str__(self):
        return f"Quote: {self.quote_text[:50]}... ({self.generated_at.strftime('%Y-%m-%d %H:%M')})"

class AutomationLog(models.Model):
    LOG_LEVELS = [
        ('info', 'Info'),
        ('warning', 'Warning'),
        ('error', 'Error'),
        ('success', 'Success'),
    ]
    
    task = models.ForeignKey(AutomationTask, on_delete=models.CASCADE)
    level = models.CharField(max_length=10, choices=LOG_LEVELS)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.task.name} - {self.level.upper()}: {self.message[:50]}..."

