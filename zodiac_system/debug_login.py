#!/usr/bin/env python
"""
Debug login issues - check sessions and user status
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from django.contrib.auth.models import User
from social_django.models import UserSocialAuth
from django.contrib.sessions.models import Session

print("🔍 Debugging Login Issues")
print("=" * 70)

# Check users
print("\n📋 USERS:")
users = User.objects.all()
for user in users:
    print(f"\n   Username: {user.username}")
    print(f"   Email: {user.email}")
    print(f"   is_active: {user.is_active}")
    print(f"   is_staff: {user.is_staff}")
    print(f"   is_superuser: {user.is_superuser}")
    print(f"   can login to admin: {user.is_staff and user.is_active}")

# Check social auth
print("\n" + "=" * 70)
print("🔗 SOCIAL AUTH CONNECTIONS:")
social_auths = UserSocialAuth.objects.all()
if social_auths.exists():
    for sa in social_auths:
        print(f"   User: {sa.user.username}")
        print(f"   Provider: {sa.provider}")
        print(f"   UID: {sa.uid}")
        print()
else:
    print("   No social auth connections found")

# Check active sessions
print("=" * 70)
print("🔐 ACTIVE SESSIONS:")
sessions = Session.objects.all()
print(f"   Total sessions: {sessions.count()}")

print("\n" + "=" * 70)
print("✅ Diagnostic complete!")
