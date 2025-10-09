#!/usr/bin/env python
"""
List all users in the database
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from django.contrib.auth.models import User

print("📋 All users in database:")
print("-" * 60)

users = User.objects.all()
if users.exists():
    for user in users:
        print(f"Username: {user.username}")
        print(f"Email: {user.email}")
        print(f"Staff: {user.is_staff}")
        print(f"Superuser: {user.is_superuser}")
        print("-" * 60)
else:
    print("No users found in database.")
