#!/usr/bin/env python
"""
Make all users superusers so they can access admin
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from django.contrib.auth.models import User

print("🔧 Making all users superusers...")
print("=" * 70)

users = User.objects.all()
print(f"\n📋 Found {users.count()} user(s)\n")

for user in users:
    print(f"Username: {user.username}")
    print(f"  Before: Staff={user.is_staff}, Superuser={user.is_superuser}")
    
    user.is_staff = True
    user.is_superuser = True
    user.save()
    
    print(f"  After:  Staff={user.is_staff}, Superuser={user.is_superuser} ✅")
    print()

print("=" * 70)
print("✅ All users now have admin access!")
print("\n💡 Try logging in again:")
print("   1. Clear cookies or use incognito")
print("   2. Go to http://127.0.0.1:8000/admin/")
print("   3. Click 'Sign in with Google'")
