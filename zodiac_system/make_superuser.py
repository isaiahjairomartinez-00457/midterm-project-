#!/usr/bin/env python
"""
Django script to make a user superuser
Run this with: python make_superuser.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from django.contrib.auth.models import User

# Get the username from Google OAuth
username = 'isaiahjairomartinez203'  # Update with actual username

try:
    user = User.objects.get(username=username)
    user.is_staff = True
    user.is_superuser = True
    user.save()
    print(f"✅ Success! User '{username}' is now a superuser with admin access.")
    print(f"   - is_staff: {user.is_staff}")
    print(f"   - is_superuser: {user.is_superuser}")
except User.DoesNotExist:
    print(f"❌ Error: User '{username}' does not exist.")
    print("   Please login with Google first to create the user.")
