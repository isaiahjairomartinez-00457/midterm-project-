from django.urls import path
from . import views

from django.views.generic import RedirectView

urlpatterns = [
    # Authentication URLs
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('auth/complete/google-oauth2/', views.social_complete_wrapper, name='google_oauth2_complete'),
    
    # Main pages
    path("", views.dashboard, name="dashboard"),
    
    # Cipher tools URLs with redirects
    path('cipher/', RedirectView.as_view(url='/ciphers/', permanent=True)),
    path('cipher/tools/', RedirectView.as_view(url='/ciphers/', permanent=True)),
    path("zodiac/", views.zodiac_calculator, name="zodiac_calculator"),
    path("ciphers/", views.cipher_tools, name="cipher_tools"),
    path("unmotivational/", views.unmotivational_view, name="unmotivational"),
    path("qrcode/", views.qrcode_generator, name="qrcode_generator"),
    path("automation/", views.automation, name="automation"),
    
    # Individual cipher tools
    path("cipher/atbash/", views.atbash_tool, name="atbash_tool"),
    path("cipher/caesar/", views.caesar_tool, name="caesar_tool"),
    path("cipher/vigenere/", views.vigenere_tool, name="vigenere_tool"),
    
    # API endpoints
    path("api/unmotivational/", views.unmotivational_api, name="unmotivational_api"),
    path("api/automation/trigger/", views.trigger_automation, name="trigger_automation"),
    path("api/automation/status/", views.automation_status, name="automation_status"),
    path("api/automation/quote/", views.generate_automated_quote, name="generate_automated_quote"),
    
    # Authentication
    path("auth/login/google-oauth2/", views.google_login, name="google_login"),
    
    # Error handlers - these are handled at the project level in urls.py
    # handler404 = 'core.views.handler404'
    # handler500 = 'core.views.handler500'
    # handler403 = 'core.views.handler403'
]
