# Setting Up Google Authentication (OAuth2)

This guide will walk you through the process of setting up Google Authentication for your Django project.

## Prerequisites
- A Google account
- Your Django project running locally (usually at `http://127.0.0.1:8000` or `http://localhost:8000`)

## Step 1: Create a Google Cloud Project

1. Go to the [Google Cloud Console](https://console.cloud.google.com/)
2. Click on the project dropdown at the top of the page
3. Click "New Project"
4. Enter a project name and click "Create"
5. Wait for the project to be created and switch to it

## Step 2: Configure OAuth Consent Screen

1. In the Google Cloud Console, go to "APIs & Services" > "OAuth consent screen"
2. Select "External" user type and click "Create"
3. Fill in the required information:
   - App name: Your application name
   - User support email: Your email
   - Developer contact information: Your email
4. Click "Save and Continue"
5. Under "Scopes", add the following scopes:
   - `userinfo.email`
   - `userinfo.profile`
6. Click "Save and Continue"
7. Under "Test Users", add your email and any other test users
8. Click "Save and Continue"

## Step 3: Create OAuth 2.0 Credentials

1. In the Google Cloud Console, go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "OAuth client ID"
3. Select "Web application" as the application type
4. Set a name for your OAuth 2.0 client
5. Add authorized redirect URIs:
   - For development: `http://127.0.0.1:8000/social-auth/complete/google-oauth2/`
   - For production: `https://your-domain.com/social-auth/complete/google-oauth2/`
6. Click "Create"
7. Copy your Client ID and Client Secret (you'll need these later)

## Step 4: Configure Your Django Project

1. Create a `.env` file in your project root (if not already present)
2. Add your Google OAuth credentials:
   ```
   GOOGLE_OAUTH2_KEY=your-client-id-here
   GOOGLE_OAUTH2_SECRET=your-client-secret-here
   ```

3. Make sure your Django settings include:
   ```python
   INSTALLED_APPS = [
       ...
       'social_django',
       ...
   ]

   AUTHENTICATION_BACKENDS = [
       'django.contrib.auth.backends.ModelBackend',
       'social_core.backends.google.GoogleOAuth2',
   ]

   SOCIAL_AUTH_URL_NAMESPACE = 'social'

   # Google OAuth2 settings
   SOCIAL_AUTH_GOOGLE_OAUTH2_KEY = os.getenv('GOOGLE_OAUTH2_KEY', '')
   SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET = os.getenv('GOOGLE_OAUTH2_SECRET', '')
   SOCIAL_AUTH_GOOGLE_OAUTH2_SCOPE = [
       'https://www.googleapis.com/auth/userinfo.email',
       'https://www.googleapis.com/auth/userinfo.profile',
   ]
   ```

4. Include social auth URLs in your project's `urls.py`:
   ```python
   urlpatterns = [
       ...
       path('social-auth/', include('social_django.urls', namespace='social')),
       ...
   ]
   ```

## Step 5: Testing the Setup

1. Run your Django development server
2. Visit `http://127.0.0.1:8000/login/`
3. Click on the "Sign in with Google" button
4. You should be redirected to Google's login page
5. After logging in, you should be redirected back to your application

## Troubleshooting

### Common Issues:

1. **Invalid Redirect URI Error**
   - Make sure your redirect URI exactly matches what's configured in Google Cloud Console
   - Check for typos and trailing slashes

2. **Client ID/Secret Not Working**
   - Verify that your .env file contains the correct credentials
   - Make sure the credentials are being loaded properly in settings.py

3. **Access Denied**
   - Check if your email is added to the test users list in OAuth consent screen
   - Verify that the required scopes are configured correctly

4. **Invalid Request Error**
   - Clear your browser cookies and try again
   - Make sure you're using the correct OAuth 2.0 credentials

## Security Notes

1. Never commit your `.env` file to version control
2. Keep your Client Secret secure
3. In production:
   - Use HTTPS
   - Update your authorized redirect URIs in Google Cloud Console
   - Consider implementing additional security measures

## Additional Resources

- [Google OAuth 2.0 Documentation](https://developers.google.com/identity/protocols/oauth2)
- [Django Social Auth Documentation](https://python-social-auth.readthedocs.io/en/latest/)
- [Google Cloud Console](https://console.cloud.google.com/)