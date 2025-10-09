from django.conf import settings
from django.core.exceptions import PermissionDenied
from social_core.pipeline.social_auth import social_user

def check_admin_email(backend, details, response, *args, **kwargs):
    """
    Pipeline function to restrict social auth to admin users
    Add this to SOCIAL_AUTH_PIPELINE in settings.py
    """
    user_email = details.get('email', '').lower()
    allowed = [e.lower() for e in getattr(settings, 'ADMIN_GOOGLE_EMAILS', [])]
    
    if user_email not in allowed:
        raise PermissionDenied("Access restricted to admin users")


def activate_user(backend, user, response, *args, **kwargs):
    """
    Pipeline function to automatically activate and grant staff access to Google OAuth users
    This allows all Google authenticated users to access the application
    """
    if user and backend.name == 'google-oauth2':
        # Ensure user is active
        if not user.is_active:
            user.is_active = True
        
        # Grant staff access so they can access the admin if needed
        if not user.is_staff:
            user.is_staff = True
        
        # Save the user
        user.save()
    
    return {'user': user}
