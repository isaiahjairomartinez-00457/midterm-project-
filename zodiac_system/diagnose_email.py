"""
Diagnose email configuration issue
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from django.conf import settings
from django.core.mail import EmailMessage
import smtplib

print("=" * 70)
print("🔍 Email Configuration Diagnostics")
print("=" * 70)

print(f"\n📧 Email Settings:")
print(f"  EMAIL_BACKEND: {settings.EMAIL_BACKEND}")
print(f"  EMAIL_HOST: {settings.EMAIL_HOST}")
print(f"  EMAIL_PORT: {settings.EMAIL_PORT}")
print(f"  EMAIL_USE_TLS: {settings.EMAIL_USE_TLS}")
print(f"  EMAIL_HOST_USER: {settings.EMAIL_HOST_USER}")
print(f"  DEFAULT_FROM_EMAIL: {settings.DEFAULT_FROM_EMAIL}")
print(f"  Password length: {len(settings.EMAIL_HOST_PASSWORD)}")
print(f"  Password: {settings.EMAIL_HOST_PASSWORD[:4]}...{settings.EMAIL_HOST_PASSWORD[-4:]}")

print("\n" + "=" * 70)
print("🧪 Testing SMTP Connection Directly...")
print("=" * 70)

try:
    # Test direct SMTP connection
    print("\n1️⃣ Connecting to SMTP server...")
    smtp = smtplib.SMTP(settings.EMAIL_HOST, settings.EMAIL_PORT, timeout=10)
    print("   ✅ Connection established")
    
    print("\n2️⃣ Starting TLS...")
    smtp.starttls()
    print("   ✅ TLS started")
    
    print(f"\n3️⃣ Authenticating with:")
    print(f"   Username: {settings.EMAIL_HOST_USER}")
    print(f"   Password: {settings.EMAIL_HOST_PASSWORD[:4]}...{settings.EMAIL_HOST_PASSWORD[-4:]}")
    
    smtp.login(settings.EMAIL_HOST_USER, settings.EMAIL_HOST_PASSWORD)
    print("   ✅ Authentication successful!")
    
    smtp.quit()
    print("\n✅ All tests passed! Email should work.")
    
except smtplib.SMTPAuthenticationError as e:
    print(f"\n❌ AUTHENTICATION FAILED!")
    print(f"   Error: {e}")
    print("\n🔑 SOLUTION:")
    print("   1. Your App Password is incorrect or expired")
    print("   2. The App Password was generated for a DIFFERENT Gmail account")
    print("   3. Steps to fix:")
    print(f"      a. Sign in to Gmail: {settings.EMAIL_HOST_USER}")
    print("      b. Go to: https://myaccount.google.com/apppasswords")
    print("      c. Create NEW App Password for 'Mail' → 'Windows Computer'")
    print("      d. Copy the 16-character password (remove spaces)")
    print("      e. Update EMAIL_HOST_PASSWORD in .env file")
    print("      f. Restart the Django server")
    
except Exception as e:
    print(f"\n❌ Connection error: {e}")

print("\n" + "=" * 70)
print("💡 Important Note:")
print("   If test_email.py works but the server doesn't, it means:")
print("   - The .env file was changed AFTER the server started")
print("   - You MUST restart the Django server to load new .env values")
print("   - Use: Ctrl+C to stop, then run: python manage.py runserver")
print("=" * 70)
