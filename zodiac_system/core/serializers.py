from rest_framework import serializers
from django.contrib.auth.models import User
from .models import AutomationTask, QuoteHistory, AutomationLog


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active', 'date_joined']
        read_only_fields = ['id', 'date_joined']


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration"""
    password = serializers.CharField(write_only=True, min_length=8, style={'input_type': 'password'})
    password2 = serializers.CharField(write_only=True, min_length=8, style={'input_type': 'password'}, label='Confirm Password')

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2', 'first_name', 'last_name']

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({'password': 'Passwords must match'})
        return data

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


class AutomationTaskSerializer(serializers.ModelSerializer):
    """Serializer for AutomationTask model"""
    class Meta:
        model = AutomationTask
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']


class QuoteHistorySerializer(serializers.ModelSerializer):
    """Serializer for QuoteHistory model"""
    class Meta:
        model = QuoteHistory
        fields = '__all__'
        read_only_fields = ['generated_at']


class AutomationLogSerializer(serializers.ModelSerializer):
    """Serializer for AutomationLog model"""
    task_name = serializers.CharField(source='task.task_name', read_only=True)
    
    class Meta:
        model = AutomationLog
        fields = ['id', 'task', 'task_name', 'level', 'message', 'timestamp']
        read_only_fields = ['timestamp']


class ZodiacCalculatorSerializer(serializers.Serializer):
    """Serializer for zodiac calculator input"""
    month = serializers.IntegerField(min_value=1, max_value=12, required=True, help_text="Month of birth (1-12)")
    day = serializers.IntegerField(min_value=1, max_value=31, required=True, help_text="Day of birth (1-31)")


class ZodiacResultSerializer(serializers.Serializer):
    """Serializer for zodiac calculator result"""
    zodiac_sign = serializers.CharField()
    element = serializers.CharField()
    ruling_planet = serializers.CharField()
    date_range = serializers.CharField()
    traits = serializers.ListField(child=serializers.CharField())
    strengths = serializers.ListField(child=serializers.CharField())
    weaknesses = serializers.ListField(child=serializers.CharField())
    compatibility = serializers.ListField(child=serializers.CharField())
    lucky_numbers = serializers.ListField(child=serializers.IntegerField())
    lucky_colors = serializers.ListField(child=serializers.CharField())


class CipherSerializer(serializers.Serializer):
    """Serializer for cipher operations"""
    text = serializers.CharField(required=True, max_length=1000)
    key = serializers.CharField(required=False, allow_blank=True, max_length=100)
    operation = serializers.ChoiceField(choices=['encrypt', 'decrypt'], default='encrypt')


class CipherResultSerializer(serializers.Serializer):
    """Serializer for cipher operation result"""
    original_text = serializers.CharField()
    result_text = serializers.CharField()
    cipher_type = serializers.CharField()
    operation = serializers.CharField()
    key_used = serializers.CharField(required=False, allow_null=True)


class QRCodeSerializer(serializers.Serializer):
    """Serializer for QR code generation"""
    text = serializers.CharField(required=True, max_length=500)
    filename = serializers.CharField(required=False, default='qrcode')


class QRCodeResultSerializer(serializers.Serializer):
    """Serializer for QR code generation result"""
    success = serializers.BooleanField()
    message = serializers.CharField()
    qr_code_url = serializers.CharField(required=False, allow_null=True)
    filename = serializers.CharField()


class UnmotivationalQuoteSerializer(serializers.Serializer):
    """Serializer for unmotivational quote result"""
    quote = serializers.CharField()
    image_url = serializers.CharField(required=False, allow_null=True)
    generated_at = serializers.DateTimeField()
