# Gmail Setup Guide for Zodiac System

## Current Status
✅ **TEMPORARY FIX ACTIVE**: Emails are now displayed in the console/terminal for testing
❌ **Gmail SMTP**: Not configured yet (credentials issue)

## Quick Test (Current Setup)
Your system is now working! When you register:
1. The OTP will be displayed in the terminal/console
2. You can copy the OTP from the terminal to complete registration
3. No actual emails are sent (console mode)

## To Enable Real Email Sending

### Step 1: Enable 2-Factor Authentication
1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Sign in with `ymaggonce21@gmail.com`
3. Under "Signing in to Google", click **2-Step Verification**
4. Follow the setup process (you'll need your phone)

### Step 2: Generate App Password
1. After enabling 2FA, go back to [Google Account Security](https://myaccount.google.com/security)
2. Under "Signing in to Google", click **App passwords**
3. Select app: **Mail**
4. Select device: **Other (Custom name)**
5. Enter name: **Zodiac System**
6. Click **Generate**
7. **COPY THE 16-CHARACTER PASSWORD** (looks like: `abcd efgh ijkl mnop`)

### Step 3: Update Settings
1. Open `zodiac_system/zodiac_system/settings.py`
2. Find line 148: `EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'`
3. Comment it out: `# EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'`
4. Uncomment line 151: `EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'`
5. Replace `YOUR_NEW_APP_PASSWORD_HERE` on line 162 with your App Password

### Step 4: Test
1. Restart your Django server
2. Try registering a new account
3. Check your email for the OTP

## Alternative: Use Different Email Service

If Gmail doesn't work, you can use:

### Outlook/Hotmail
```python
EMAIL_HOST = 'smtp-mail.outlook.com'
EMAIL_PORT = 587
EMAIL_HOST_USER = 'your-email@outlook.com'
EMAIL_HOST_PASSWORD = 'your-password'
```

### Yahoo Mail
```python
EMAIL_HOST = 'smtp.mail.yahoo.com'
EMAIL_PORT = 587
EMAIL_HOST_USER = 'your-email@yahoo.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

## Troubleshooting

### Error: "Username and Password not accepted"
- Make sure 2FA is enabled
- Use App Password, not regular password
- Check if App Password is correct (16 characters)

### Error: "Less secure app access"
- Gmail no longer supports this
- Must use App Passwords with 2FA

### Error: "Connection refused"
- Check internet connection
- Verify SMTP settings
- Try different email service

## Current Working Solution
For now, your system works with console emails. The OTP will appear in your terminal when you register, and you can copy it from there to complete the registration process.