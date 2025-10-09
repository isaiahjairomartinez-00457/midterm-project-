from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import api_views

# Create a router and register viewsets
router = DefaultRouter()
router.register(r'users', api_views.UserViewSet, basename='user')
router.register(r'automation/tasks', api_views.AutomationTaskViewSet, basename='automation-task')
router.register(r'automation/history', api_views.QuoteHistoryViewSet, basename='quote-history')
router.register(r'automation/logs', api_views.AutomationLogViewSet, basename='automation-log')

# URL patterns
urlpatterns = [
    # API Root
    path('', api_views.api_root, name='api-root'),
    
    # Authentication
    path('register/', api_views.register_api, name='api-register'),
    
    # Zodiac Calculator
    path('zodiac/', api_views.zodiac_calculator_api, name='api-zodiac'),
    
    # Cipher APIs
    path('cipher/atbash/', api_views.atbash_cipher_api, name='api-atbash'),
    path('cipher/caesar/', api_views.caesar_cipher_api, name='api-caesar'),
    path('cipher/vigenere/', api_views.vigenere_cipher_api, name='api-vigenere'),
    
    # QR Code Generator
    path('qrcode/', api_views.qrcode_generator_api, name='api-qrcode'),
    
    # Unmotivational Quotes
    path('unmotivational/', api_views.unmotivational_quote_api, name='api-unmotivational'),
    
    # Include router URLs
    path('', include(router.urls)),
]
