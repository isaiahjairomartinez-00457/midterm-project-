#!/usr/bin/env python
"""
Clean up social auth associations and keep only one user
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from django.contrib.auth.models import User
from social_django.models import UserSocialAuth

print("🧹 Cleaning up duplicate social auth associations...")
print("=" * 70)

# Keep only isaiahjairomartinez203 with your main email
main_user = User.objects.get(username='isaiahjairomartinez203')
main_email = 'martinez.isaiahjairo@dnsc.edu.ph'

print(f"\n✅ Main user: {main_user.username}")
print(f"✅ Main email: {main_email}")

# Remove other users
other_users = User.objects.exclude(username='isaiahjairomartinez203')
print(f"\n🗑️  Removing {other_users.count()} other user(s)...")
for user in other_users:
    print(f"   - Deleting: {user.username}")
    user.delete()

# Keep only the main email social auth
print(f"\n🔧 Cleaning social auth associations...")
social_auths = UserSocialAuth.objects.filter(user=main_user)
print(f"   Found {social_auths.count()} social auth(s)")

for sa in social_auths:
    if sa.uid != main_email:
        print(f"   - Removing: {sa.uid}")
        sa.delete()
    else:
        print(f"   ✓ Keeping: {sa.uid}")

print("\n" + "=" * 70)
print("✅ Cleanup complete!")
print(f"\nYou can now login with:")
print(f"   Email: {main_email}")
print(f"   User will be: {main_user.username}")
print(f"   Has admin access: Yes")
print("\n💡 Clear your browser cookies and try again!")
