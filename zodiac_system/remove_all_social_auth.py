#!/usr/bin/env python
"""
Remove all social auth associations and start fresh
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from django.contrib.auth.models import User
from social_django.models import UserSocialAuth

print("🧹 Removing all social auth associations...")
print("=" * 70)

# Delete all social auth associations
social_auths = UserSocialAuth.objects.all()
count = social_auths.count()
print(f"\n🗑️  Found {count} social auth association(s)")

for sa in social_auths:
    print(f"   - Removing: {sa.provider} - {sa.uid}")
    sa.delete()

print(f"\n✅ Deleted all {count} social auth association(s)")

# Show remaining users
print("\n" + "=" * 70)
print("📋 Users in database:")
users = User.objects.all()
for user in users:
    print(f"   - Username: {user.username}")
    print(f"     Email: {user.email}")
    print(f"     Staff: {user.is_staff}")
    print(f"     Superuser: {user.is_superuser}")
    print()

print("=" * 70)
print("✅ All social auth associations removed!")
print("\n💡 Now you can:")
print("   1. Clear your browser cookies")
print("   2. Go to http://127.0.0.1:8000/login/")
print("   3. Click 'Sign in with Google'")
print("   4. A new fresh association will be created")
