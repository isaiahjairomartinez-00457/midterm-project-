"""
Test automation feature by simulating the "Generate Now" button click
"""
import os
import django
import requests

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from django.contrib.auth.models import User
from django.test import Client

print("=" * 70)
print("🧪 Testing Automation Feature - Generate Now Button")
print("=" * 70)

# Get a logged-in user
user = User.objects.filter(email='isaiahjairomartinez203@gmail.com').first()
if not user:
    user = User.objects.first()

print(f"\n👤 Testing with user: {user.username}")
print(f"📧 Email: {user.email}")
print("=" * 70)

# Create a client and log in
client = Client()
client.force_login(user)

print("\n🚀 Simulating 'Generate Now' button click...")
print("📍 URL: http://127.0.0.1:8000/automation/generate/")

try:
    # Make POST request to generate automated quote
    response = client.post('/automation/generate/')
    
    print(f"\n📊 Response Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ SUCCESS! Automation triggered")
        print(f"\n📝 Response Data:")
        print(f"  - Success: {data.get('success')}")
        print(f"  - Message: {data.get('message')}")
        print(f"  - Quote: {data.get('quote')}")
        print(f"  - QR Code: {data.get('qr_code_path')}")
        
        if data.get('email_sent'):
            print(f"\n✉️ EMAIL SENT SUCCESSFULLY!")
            print(f"  - Recipient: {data.get('email_address')}")
            print(f"\n🎉 Check your inbox: {user.email}")
            print(f"📬 (Don't forget to check spam folder!)")
        else:
            print(f"\n⚠️ Email NOT sent")
            if 'email_error' in data:
                print(f"  - Error: {data.get('email_error')}")
    else:
        print(f"❌ FAILED! Status code: {response.status_code}")
        print(f"Response: {response.content.decode()}")
        
except Exception as e:
    print(f"\n❌ ERROR during test:")
    print(f"  Type: {type(e).__name__}")
    print(f"  Message: {str(e)}")

print("\n" + "=" * 70)
print("💡 To test manually:")
print("  1. Go to: http://127.0.0.1:8000/automation/")
print("  2. Click the 'Generate Now' button")
print("  3. Check your email inbox!")
print("=" * 70)
