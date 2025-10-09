# 📧 Email Automation Setup Guide

This guide will help you configure Gmail SMTP to send automated unmotivational quotes with QR codes directly to your email when clicking the "Generate Now" button on the `/automation/` page.

---

## 🎯 Overview

When you click the **"Generate Now"** button:
1. System generates a unique unmotivational quote
2. Creates a QR code with timestamp
3. Saves the quote to your history
4. **Sends an email** to your account with:
   - The quote text
   - Generation timestamp
   - QR code as PNG attachment
5. Logs the automation event

---

## 📋 Prerequisites

- Gmail account (or Google Workspace email)
- Python virtual environment activated
- Django project running

---

## 🔧 Step 1: Generate Gmail App Password

Google requires **App Passwords** for third-party applications. Follow these steps:

### 1.1 Enable 2-Factor Authentication (2FA)

1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Click on **"2-Step Verification"**
3. Follow the prompts to enable 2FA (required for App Passwords)

### 1.2 Create App Password

1. Go to [Google App Passwords](https://myaccount.google.com/apppasswords)
   - Or navigate: Google Account → Security → 2-Step Verification → App passwords
2. Sign in if prompted
3. Under "Select app", choose **"Mail"**
4. Under "Select device", choose **"Windows Computer"** (or your device)
5. Click **"Generate"**
6. Copy the **16-character password** (e.g., `abcd efgh ijkl mnop`)
   - ⚠️ **IMPORTANT**: Save this immediately - you can't view it again!
7. Click **"Done"**

### 1.3 App Password Format

```
Original:  abcd efgh ijkl mnop
Use in .env: abcdefghijklmnop  (remove spaces)
```

---

## ⚙️ Step 2: Configure Email Settings

### 2.1 Edit `.env` File

Open the `.env` file in the root directory (`zodiac_system/.env`) and update the email configuration:

```bash
# Email Configuration (Gmail SMTP)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=abcdefghijklmnop
DEFAULT_FROM_EMAIL=your-email@gmail.com
```

**Replace the following:**
- `your-email@gmail.com` → Your Gmail address (2 places)
- `abcdefghijklmnop` → Your 16-character App Password (no spaces)

### 2.2 Example Configuration

```bash
# Email Configuration (Gmail SMTP)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=martinez.isaiahjairo@dnsc.edu.ph
EMAIL_HOST_PASSWORD=xyzw1234abcd5678
DEFAULT_FROM_EMAIL=martinez.isaiahjairo@dnsc.edu.ph
```

### 2.3 Security Notes

⚠️ **NEVER commit `.env` to Git!** - Make sure `.env` is in `.gitignore`

✅ The `.env` file is already configured in `settings.py`:
```python
EMAIL_BACKEND = os.getenv('EMAIL_BACKEND', 'django.core.mail.backends.console.EmailBackend')
EMAIL_HOST = os.getenv('EMAIL_HOST', 'smtp.gmail.com')
EMAIL_PORT = int(os.getenv('EMAIL_PORT', '587'))
EMAIL_USE_TLS = os.getenv('EMAIL_USE_TLS', 'True') == 'True'
EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD', '')
DEFAULT_FROM_EMAIL = os.getenv('DEFAULT_FROM_EMAIL', 'noreply@zodiacsystem.com')
```

---

## 🧪 Step 3: Test Email Functionality

### 3.1 Restart Django Server

After editing `.env`, restart your server:

```powershell
# Stop the server (Ctrl+C in the terminal)

# Restart the server
python manage.py runserver
```

### 3.2 Test Email Sending

1. Open your browser: http://127.0.0.1:8000/automation/
2. Click the **"Generate Now"** button
3. Wait for the success message
4. Check your email inbox (Gmail)

### 3.3 Expected Email

**Subject**: 🎯 Your Daily Unmotivational Quote

**Body**:
```
Quote: [Your unmotivational phrase]

Generated: [Timestamp]
```

**Attachment**: `unmotivational_auto_YYYYMMDD_HHMMSS.png` (QR code)

### 3.4 Check Logs

View automation logs in the database:

```python
# In Django shell (python manage.py shell)
from core.models import AutomationLog
logs = AutomationLog.objects.all().order_by('-timestamp')[:5]
for log in logs:
    print(f"{log.timestamp}: {log.message}")
```

---

## 🔍 Step 4: Troubleshooting

### Problem 1: "SMTPAuthenticationError: Username and Password not accepted"

**Causes:**
- Wrong email or App Password
- App Password has spaces
- 2FA not enabled

**Solutions:**
1. Double-check your email address in `.env`
2. Verify App Password (no spaces): `abcdefghijklmnop`
3. Generate a new App Password
4. Ensure 2FA is enabled on your Google account

---

### Problem 2: "SMTPException: STARTTLS extension not supported"

**Causes:**
- Wrong EMAIL_HOST or EMAIL_PORT

**Solutions:**
1. Verify settings:
   ```bash
   EMAIL_HOST=smtp.gmail.com
   EMAIL_PORT=587
   EMAIL_USE_TLS=True
   ```
2. Check firewall/antivirus blocking port 587

---

### Problem 3: Email Not Received

**Causes:**
- Email in spam folder
- Wrong recipient email
- Gmail blocked suspicious activity

**Solutions:**
1. Check **Spam/Junk** folder
2. Verify user's email in Django admin: http://127.0.0.1:8000/admin/auth/user/
3. Check [Google Account Activity](https://myaccount.google.com/notifications) for blocked sign-ins
4. Allow less secure apps (not recommended): [Google Account Security](https://myaccount.google.com/lesssecureapps)

---

### Problem 4: "ConnectionRefusedError: [Errno 10061]"

**Causes:**
- Firewall blocking SMTP
- Antivirus blocking port 587

**Solutions:**
1. Temporarily disable firewall/antivirus
2. Add exception for Python or port 587
3. Try alternative port:
   ```bash
   EMAIL_PORT=465
   EMAIL_USE_TLS=False
   EMAIL_USE_SSL=True
   ```

---

### Problem 5: Email Works in Shell but Not in Browser

**Causes:**
- `.env` not loaded properly
- Server not restarted after `.env` changes

**Solutions:**
1. Restart Django server:
   ```powershell
   # Ctrl+C to stop
   python manage.py runserver
   ```
2. Verify `.env` loading:
   ```python
   # In Django shell
   from django.conf import settings
   print(settings.EMAIL_HOST_USER)  # Should show your email
   print(settings.EMAIL_HOST_PASSWORD)  # Should show your App Password
   ```

---

## 🧑‍💻 Step 5: Testing with Django Shell

Test email sending manually:

```python
# Activate virtual environment
# .venv\Scripts\activate

# Open Django shell
python manage.py shell

# Test email
from django.core.mail import send_mail
from django.conf import settings

send_mail(
    subject='Test Email from Zodiac System',
    message='This is a test email.',
    from_email=settings.DEFAULT_FROM_EMAIL,
    recipient_list=['your-email@gmail.com'],
    fail_silently=False,
)

# Should print: 1 (email sent successfully)
```

If you see `1`, email configuration is working! 🎉

---

## 📊 Step 6: Monitoring Email Activity

### 6.1 Check Automation Logs (Database)

```python
# Django shell
from core.models import AutomationLog

# Recent logs
logs = AutomationLog.objects.all().order_by('-timestamp')[:10]
for log in logs:
    print(f"[{log.timestamp}] {log.event_type}: {log.message}")
```

### 6.2 Check Quote History

```python
# Django shell
from core.models import QuoteHistory

# Recent quotes
quotes = QuoteHistory.objects.all().order_by('-generated_at')[:5]
for quote in quotes:
    print(f"User: {quote.user.email}")
    print(f"Quote: {quote.phrase}")
    print(f"QR: {quote.qr_code_path}")
    print("---")
```

### 6.3 Check Gmail Sent Folder

1. Open Gmail: https://mail.google.com
2. Go to **"Sent"** folder
3. You should see sent emails with subject: "🎯 Your Daily Unmotivational Quote"

---

## 🌐 Step 7: Testing with Different Email Providers

### Gmail (Recommended)
```bash
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
```

### Outlook/Hotmail
```bash
EMAIL_HOST=smtp-mail.outlook.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@outlook.com
```

### Yahoo Mail
```bash
EMAIL_HOST=smtp.mail.yahoo.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@yahoo.com
```

### Custom SMTP Server
```bash
EMAIL_HOST=smtp.yourprovider.com
EMAIL_PORT=587  # or 465 for SSL
EMAIL_USE_TLS=True  # or EMAIL_USE_SSL=True
EMAIL_HOST_USER=your-email@yourprovider.com
```

---

## 🎨 Step 8: Email Customization (Optional)

### 8.1 Customize Email Subject

Edit `core/views.py` → `generate_automated_quote()`:

```python
subject = '🎯 Your Daily Unmotivational Quote'  # Change this
```

### 8.2 Customize Email Body

```python
body = f"""
🚀 Zodiac System Alert

Your unmotivational quote has arrived!

📝 Quote: {phrase}

⏰ Generated: {timezone.now().strftime('%B %d, %Y at %I:%M %p')}

🔗 View your history: http://127.0.0.1:8000/quotes/history/

---
Zodiac System | Automated Quote Generator
"""
```

### 8.3 Add HTML Email (Advanced)

```python
from django.core.mail import EmailMultiAlternatives

email = EmailMultiAlternatives(subject, body, from_email, [user.email])

html_content = f"""
<html>
<body style="font-family: Arial, sans-serif;">
    <h2 style="color: #4A90E2;">🎯 Your Daily Unmotivational Quote</h2>
    <p style="font-size: 18px; font-style: italic;">"{phrase}"</p>
    <p style="color: #666;">Generated: {timezone.now()}</p>
    <img src="cid:qrcode" alt="QR Code" style="width: 300px;">
</body>
</html>
"""

email.attach_alternative(html_content, "text/html")
email.attach(qr_filename, file_data, 'image/png')
email.send()
```

---

## 📝 Quick Reference

### File Locations
- Email settings: `zodiac_system/.env`
- Django settings: `zodiac_system/zodiac_system/settings.py`
- Email logic: `zodiac_system/core/views.py` → `generate_automated_quote()`
- QR codes: `zodiac_system/media/unmotivational_auto_*.png`

### Key Settings
```bash
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=your-email@gmail.com
```

### Testing Commands
```powershell
# Restart server
python manage.py runserver

# Test in shell
python manage.py shell
>>> from django.core.mail import send_mail
>>> send_mail('Test', 'Body', 'from@example.com', ['to@example.com'])

# Check logs
>>> from core.models import AutomationLog
>>> AutomationLog.objects.latest('timestamp')
```

---

## ✅ Success Checklist

- [ ] 2FA enabled on Google account
- [ ] App Password generated (16 characters)
- [ ] `.env` file updated with email credentials
- [ ] Django server restarted
- [ ] "Generate Now" button clicked
- [ ] Email received in inbox (check spam too)
- [ ] QR code attachment verified
- [ ] AutomationLog entry created

---

## 🆘 Need More Help?

### Resources
- [Django Email Documentation](https://docs.djangoproject.com/en/5.2/topics/email/)
- [Gmail App Passwords](https://support.google.com/accounts/answer/185833)
- [Google 2FA Setup](https://support.google.com/accounts/answer/185839)

### Common Links
- Google Account Security: https://myaccount.google.com/security
- Google App Passwords: https://myaccount.google.com/apppasswords
- Gmail: https://mail.google.com

### Support
If you're still having issues:
1. Check the logs: `zodiac_system/logs/django.log`
2. View automation logs in database
3. Test email in Django shell first
4. Verify `.env` file has no syntax errors
5. Ensure virtual environment is activated

---

## 🎉 Congratulations!

You've successfully configured email automation for the Zodiac System! Every time you click "Generate Now", you'll receive a personalized unmotivational quote with a QR code directly in your inbox.

Happy demotivating! 😄

---

*Last updated: January 2025*
*Zodiac System v1.0*
