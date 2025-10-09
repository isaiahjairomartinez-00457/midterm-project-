"""
Test email sending functionality
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from django.core.mail import EmailMessage
from django.conf import settings

print("=" * 60)
print("Testing Email Configuration")
print("=" * 60)
print(f"EMAIL_BACKEND: {settings.EMAIL_BACKEND}")
print(f"EMAIL_HOST: {settings.EMAIL_HOST}")
print(f"EMAIL_PORT: {settings.EMAIL_PORT}")
print(f"EMAIL_USE_TLS: {settings.EMAIL_USE_TLS}")
print(f"EMAIL_HOST_USER: {settings.EMAIL_HOST_USER}")
print(f"DEFAULT_FROM_EMAIL: {settings.DEFAULT_FROM_EMAIL}")
print(f"Password length: {len(settings.EMAIL_HOST_PASSWORD)}")
print("=" * 60)

try:
    print("\nSending test email...")
    
    email = EmailMessage(
        subject='🧪 Test Email from Zodiac System',
        body='This is a test email to verify email configuration is working correctly.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[settings.EMAIL_HOST_USER],  # Send to yourself
    )
    
    result = email.send(fail_silently=False)
    
    if result == 1:
        print("✅ SUCCESS! Email sent successfully!")
        print(f"✉️ Email sent to: {settings.EMAIL_HOST_USER}")
        print("\nCheck your inbox (and spam folder) for the test email.")
    else:
        print("❌ FAILED! Email was not sent.")
        
except Exception as e:
    print(f"❌ ERROR sending email:")
    print(f"Error type: {type(e).__name__}")
    print(f"Error message: {str(e)}")
    
    if "Username and Password not accepted" in str(e):
        print("\n🔑 SOLUTION:")
        print("1. Your Gmail App Password is incorrect or expired")
        print("2. Generate a new App Password at: https://myaccount.google.com/apppasswords")
        print("3. Update EMAIL_HOST_PASSWORD in .env file")
        print("4. Make sure to remove all spaces from the App Password")
    elif "STARTTLS" in str(e):
        print("\n🔧 SOLUTION:")
        print("1. Check your firewall/antivirus settings")
        print("2. Ensure port 587 is not blocked")
    elif "Connection refused" in str(e):
        print("\n🌐 SOLUTION:")
        print("1. Check your internet connection")
        print("2. Verify EMAIL_HOST and EMAIL_PORT in .env")

print("=" * 60)
