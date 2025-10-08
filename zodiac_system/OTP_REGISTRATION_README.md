# 🔐 Django OTP Registration System

A complete Django registration system with One-Time Password (OTP) email verification using Gmail SMTP.

## ✨ Features

- **Secure Registration**: Email-based OTP verification
- **Gmail SMTP Integration**: Professional email delivery
- **Beautiful Templates**: Modern, responsive UI
- **Security Features**: Account blocking, attempt limiting
- **Comprehensive Logging**: Detailed email and system logs
- **Testing Tools**: Built-in email testing functionality

## 🚀 Quick Start

### 1. Setup Gmail Authentication

```bash
# Run the setup script
python setup_email.py
```

Or manually:

1. **Enable 2FA** on your Gmail account
2. **Generate App Password**:
   - Go to Google Account > Security > App passwords
   - Select "Mail" and "Other (Custom name)"
   - Enter "Zodiac System" as name
   - Copy the 16-character password

3. **Create .env file**:
```bash
# .env
GMAIL_USER=your-email@gmail.com
GMAIL_APP_PASSWORD=your-16-char-app-password
```

### 2. Install Dependencies

```bash
pip install python-dotenv
```

### 3. Run Migrations

```bash
python manage.py migrate
```

### 4. Test Email Functionality

```bash
# Test basic email
python manage.py test_email --email="test@example.com"

# Test OTP email
python manage.py test_email --email="test@example.com" --test-otp
```

### 5. Start Development Server

```bash
python manage.py runserver
```

## 📧 Email Configuration

### Gmail SMTP Settings

```python
# settings.py
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_USE_SSL = False
EMAIL_HOST_USER = os.getenv('GMAIL_USER')
EMAIL_HOST_PASSWORD = os.getenv('GMAIL_APP_PASSWORD')
DEFAULT_FROM_EMAIL = f'Zodiac System <{EMAIL_HOST_USER}>'
```

### Environment Variables

Create a `.env` file in your project root:

```bash
GMAIL_USER=your-email@gmail.com
GMAIL_APP_PASSWORD=your-app-password
SECRET_KEY=your-secret-key
```

## 🔄 Registration Workflow

1. **User Registration**:
   - User fills registration form
   - Account created but `is_active=False`
   - OTP generated and sent via email

2. **OTP Verification**:
   - User receives email with 6-digit OTP
   - OTP valid for 10 minutes
   - User enters OTP on verification page

3. **Account Activation**:
   - OTP verified successfully
   - Account activated (`is_active=True`)
   - Welcome email sent
   - User redirected to login

## 🛠️ API Endpoints

### Authentication URLs

```python
# Registration
POST /register/
- username, email, password1, password2

# OTP Verification
POST /verify-otp/<user_id>/<otp_type>/
- otp (6-digit code)

# Resend OTP
GET /resend-otp/<user_id>/<otp_type>/

# Login (with 2FA)
POST /login/
- username, password

# Test Email (superuser only)
GET/POST /test-email/
```

### Management Commands

```bash
# Test email sending
python manage.py test_email --email="test@example.com"
python manage.py test_email --email="test@example.com" --test-otp

# Create superuser
python manage.py createsuperuser
```

## 📁 File Structure

```
zodiac_system/
├── core/
│   ├── models.py              # User, OTP models
│   ├── views.py               # Registration, OTP views
│   ├── forms.py               # Registration, OTP forms
│   ├── utils/
│   │   └── email_utils.py     # Email sending functions
│   └── templates/
│       ├── auth/
│       │   ├── register.html
│       │   ├── verify_otp.html
│       │   └── test_email.html
│       └── emails/
│           ├── otp_email.html
│           └── welcome_email.html
├── zodiac_system/
│   └── settings.py            # SMTP configuration
├── setup_email.py             # Email setup script
└── GMAIL_SETUP_GUIDE.md       # Detailed Gmail setup
```

## 🔒 Security Features

### Account Protection
- **3-Attempt Rule**: Account blocked after 3 failed login attempts
- **OTP Expiration**: Codes expire after 10 minutes
- **One-Time Use**: OTPs can only be used once
- **Secure Storage**: Passwords hashed, OTPs encrypted

### Email Security
- **TLS Encryption**: All emails sent over encrypted connection
- **App Passwords**: No real Gmail passwords stored
- **Environment Variables**: Credentials not in code
- **Rate Limiting**: Prevents email spam

## 🧪 Testing

### Manual Testing

1. **Registration Test**:
   ```
   http://127.0.0.1:8000/register/
   ```

2. **Email Test** (Superuser):
   ```
   http://127.0.0.1:8000/test-email/
   ```

3. **Command Line Test**:
   ```bash
   python manage.py test_email --email="your-email@example.com"
   ```

### Automated Testing

```python
# tests.py
from django.test import TestCase
from django.core.mail import outbox
from core.models import User, OTP

class OTPRegistrationTest(TestCase):
    def test_otp_generation(self):
        user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        otp = OTP.objects.create(user=user, otp_type='registration')
        self.assertEqual(len(otp.otp_code), 6)
        self.assertTrue(otp.is_valid())
```

## 🐛 Troubleshooting

### Common Issues

1. **"Username and Password not accepted"**:
   - Use App Password, not regular Gmail password
   - Ensure 2FA is enabled

2. **"Connection refused"**:
   - Check internet connection
   - Verify firewall settings

3. **"Authentication failed"**:
   - Double-check App Password (16 characters)
   - Verify Gmail address is correct

4. **Emails not sending**:
   - Check logs in `logs/django.log`
   - Test with `python manage.py test_email`
   - Verify SMTP settings

### Debug Mode

Enable detailed logging in `settings.py`:

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'core.utils.email_utils': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
}
```

## 📊 Monitoring

### Logs Location
- **Application Logs**: `logs/django.log`
- **Email Logs**: Console output and log file
- **Error Logs**: Django error pages (DEBUG=True)

### Key Metrics
- OTP generation rate
- Email delivery success rate
- Failed login attempts
- Account activation rate

## 🔧 Customization

### Email Templates
Edit templates in `core/templates/emails/`:
- `otp_email.html` - OTP verification email
- `welcome_email.html` - Welcome message

### OTP Settings
Modify in `core/models.py`:
```python
class OTP(models.Model):
    # Change expiration time
    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(minutes=15)  # 15 minutes
```

### Security Settings
Adjust in `core/views.py`:
```python
# Change max failed attempts
if user.failed_attempts >= 5:  # 5 attempts instead of 3
    user.is_blocked = True
```

## 📞 Support

For issues or questions:
1. Check the logs in `logs/django.log`
2. Review the Gmail setup guide
3. Test with the built-in email tester
4. Verify your Gmail account settings

---

**Version**: 1.0.0  
**Django**: 5.2.6  
**Python**: 3.13+  
**Last Updated**: September 2024
