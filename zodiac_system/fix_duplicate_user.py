#!/usr/bin/env python
"""
Fix AuthAlreadyAssociated error by removing duplicate users
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from django.contrib.auth.models import User
from social_django.models import UserSocialAuth

print("🔍 Checking for duplicate users and social auth accounts...")
print("=" * 70)

# List all users
users = User.objects.all()
print(f"\n📋 Found {users.count()} users:")
for user in users:
    print(f"\n   Username: {user.username}")
    print(f"   Email: {user.email}")
    print(f"   Staff: {user.is_staff}")
    print(f"   Superuser: {user.is_superuser}")
    
    # Check social auth associations
    social_auths = UserSocialAuth.objects.filter(user=user)
    if social_auths.exists():
        print(f"   Social Auth: {social_auths.count()} account(s)")
        for sa in social_auths:
            print(f"      - Provider: {sa.provider}, UID: {sa.uid}")

print("\n" + "=" * 70)

# Find the user we want to keep (the one with admin privileges)
admin_user = User.objects.filter(username='isaiahjairomartine', is_superuser=True).first()

# Find the duplicate user without admin privileges
duplicate_user = User.objects.filter(username='isaiahjairomartinez203', is_superuser=False).first()

if admin_user and duplicate_user:
    print(f"\n🔧 Fixing the issue...")
    print(f"   Keeping: {admin_user.username} (has admin access)")
    print(f"   Removing: {duplicate_user.username} (duplicate)")
    
    # Transfer social auth from duplicate to admin user if needed
    duplicate_social_auths = UserSocialAuth.objects.filter(user=duplicate_user)
    if duplicate_social_auths.exists():
        print(f"\n   Transferring {duplicate_social_auths.count()} social auth(s) to admin user...")
        for sa in duplicate_social_auths:
            # Check if admin user already has this social auth
            if not UserSocialAuth.objects.filter(user=admin_user, provider=sa.provider, uid=sa.uid).exists():
                sa.user = admin_user
                sa.save()
                print(f"      ✓ Transferred {sa.provider} auth")
            else:
                print(f"      - Already exists, deleting duplicate")
                sa.delete()
    
    # Delete the duplicate user
    duplicate_user.delete()
    print(f"\n✅ Successfully removed duplicate user '{duplicate_user.username}'")
    print(f"✅ You can now login with your Google account!")
    
elif not duplicate_user:
    print("\n✅ No duplicate user found. Issue may already be resolved.")
else:
    print("\n⚠️  Could not find the expected users to fix.")

print("\n" + "=" * 70)
print("🔄 Current users after cleanup:")
for user in User.objects.all():
    print(f"   - {user.username} (Staff: {user.is_staff}, Superuser: {user.is_superuser})")
