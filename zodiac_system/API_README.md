# AstroCrypt Security System - Django REST API

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8+
- Virtual environment activated
- Django 5.2.6
- Django REST Framework 3.16.1

### Installation

1. **Install Dependencies**
```bash
cd "C:\Users\Isaiah Jairo Martine\OneDrive\Desktop\zodiac System"
.venv\Scripts\activate
cd zodiac_system
pip install -r requirements.txt
```

2. **Run Migrations** (if needed)
```bash
python manage.py makemigrations
python manage.py migrate
```

3. **Run the Development Server**
```bash
python manage.py runserver
```

The API will be available at: **http://127.0.0.1:8000/api/**

---

## 📚 API Endpoints

### 🔐 Authentication

#### Register New User
- **URL**: `/api/register/`
- **Method**: `POST`
- **Auth Required**: No
- **Body**:
```json
{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "strongpassword123",
    "password2": "strongpassword123",
    "first_name": "John",
    "last_name": "Doe"
}
```

#### Get Current User Profile
- **URL**: `/api/users/me/`
- **Method**: `GET`
- **Auth Required**: Yes

#### Login (Session)
- **URL**: `/api-auth/login/`
- **Method**: `POST`
- **Auth Required**: No

#### Logout
- **URL**: `/api-auth/logout/`
- **Method**: `POST`
- **Auth Required**: Yes

---

### ♈ Zodiac Calculator

#### Calculate Zodiac Sign
- **URL**: `/api/zodiac/`
- **Method**: `POST`
- **Auth Required**: No
- **Body**:
```json
{
    "month": 3,
    "day": 21
}
```
- **Response**:
```json
{
    "month": 3,
    "day": 21,
    "zodiac_sign": "Aries",
    "zodiac_info": {
        "element": "Fire",
        "ruling_planet": "Mars",
        "date_range": "March 21 - April 19",
        "traits": ["Courageous", "Determined", "Confident"],
        "strengths": ["Leadership", "Initiative", "Competitive"],
        "weaknesses": ["Impatient", "Impulsive", "Aggressive"],
        "compatibility": ["Leo", "Sagittarius", "Gemini"],
        "lucky_numbers": [1, 9, 19],
        "lucky_colors": ["Red", "Scarlet"]
    }
}
```

---

### 🔐 Cipher Tools

#### Atbash Cipher
- **URL**: `/api/cipher/atbash/`
- **Method**: `POST`
- **Auth Required**: No
- **Body**:
```json
{
    "text": "Hello World",
    "operation": "encrypt"
}
```

#### Caesar Cipher
- **URL**: `/api/cipher/caesar/`
- **Method**: `POST`
- **Auth Required**: No
- **Body**:
```json
{
    "text": "Hello World",
    "key": "3",
    "operation": "encrypt"
}
```

#### Vigenère Cipher
- **URL**: `/api/cipher/vigenere/`
- **Method**: `POST`
- **Auth Required**: No
- **Body**:
```json
{
    "text": "Hello World",
    "key": "SECRET",
    "operation": "encrypt"
}
```

---

### 📱 QR Code Generator

#### Generate QR Code
- **URL**: `/api/qrcode/`
- **Method**: `POST`
- **Auth Required**: No
- **Body**:
```json
{
    "text": "Hello World",
    "filename": "my_qrcode"
}
```
- **Response**:
```json
{
    "success": true,
    "message": "QR code generated successfully",
    "qr_code_url": "/media/my_qrcode.png",
    "filename": "my_qrcode"
}
```

---

### 💭 Unmotivational Quotes

#### Get Random Quote
- **URL**: `/api/unmotivational/`
- **Method**: `GET`
- **Auth Required**: No
- **Response**:
```json
{
    "quote": "Success is just failure that hasn't happened yet",
    "image_url": null,
    "generated_at": "2025-10-09T10:59:00Z"
}
```

---

### 🤖 Automation Management

#### List Automation Tasks
- **URL**: `/api/automation/tasks/`
- **Method**: `GET`
- **Auth Required**: Yes

#### Create Automation Task
- **URL**: `/api/automation/tasks/`
- **Method**: `POST`
- **Auth Required**: Yes
- **Body**:
```json
{
    "task_name": "Daily Quote",
    "task_type": "quote",
    "schedule_time": "09:00:00",
    "is_active": true,
    "description": "Send daily quote"
}
```

#### Get Quote History
- **URL**: `/api/automation/history/`
- **Method**: `GET`
- **Auth Required**: Yes

#### Get Automation Logs
- **URL**: `/api/automation/logs/`
- **Method**: `GET`
- **Auth Required**: Yes

---

### 👥 User Management

#### List Users (Admin Only)
- **URL**: `/api/users/`
- **Method**: `GET`
- **Auth Required**: Yes (Staff)

#### Get User Details
- **URL**: `/api/users/{id}/`
- **Method**: `GET`
- **Auth Required**: Yes

---

## 🧪 Testing the API

### Using cURL

**Test Zodiac Calculator:**
```bash
curl -X POST http://127.0.0.1:8000/api/zodiac/ \
  -H "Content-Type: application/json" \
  -d "{\"month\": 5, \"day\": 15}"
```

**Test Caesar Cipher:**
```bash
curl -X POST http://127.0.0.1:8000/api/cipher/caesar/ \
  -H "Content-Type: application/json" \
  -d "{\"text\": \"Hello\", \"key\": \"3\", \"operation\": \"encrypt\"}"
```

**Test Register:**
```bash
curl -X POST http://127.0.0.1:8000/api/register/ \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"testuser\", \"email\": \"test@example.com\", \"password\": \"testpass123\", \"password2\": \"testpass123\"}"
```

### Using Python Requests

```python
import requests

# Test Zodiac Calculator
response = requests.post('http://127.0.0.1:8000/api/zodiac/', json={
    'month': 3,
    'day': 21
})
print(response.json())

# Test Caesar Cipher
response = requests.post('http://127.0.0.1:8000/api/cipher/caesar/', json={
    'text': 'Secret Message',
    'key': '5',
    'operation': 'encrypt'
})
print(response.json())
```

### Using Postman

1. Open Postman
2. Create a new request
3. Set method to POST
4. Enter URL: `http://127.0.0.1:8000/api/zodiac/`
5. Go to Body → raw → JSON
6. Enter request body
7. Click Send

---

## 🌐 Browsable API

Visit **http://127.0.0.1:8000/api/** in your browser to access the interactive API documentation powered by Django REST Framework's browsable API.

You can:
- View all available endpoints
- Test endpoints directly from the browser
- See request/response formats
- Try authentication

---

## 🔒 Authentication Methods

The API supports multiple authentication methods:

1. **Session Authentication** - For web browsers
2. **Basic Authentication** - For API clients
3. **Google OAuth2** - For social login

### Example with Authentication:

```python
import requests

# Login first
session = requests.Session()
session.post('http://127.0.0.1:8000/api-auth/login/', data={
    'username': 'your_username',
    'password': 'your_password'
})

# Now make authenticated requests
response = session.get('http://127.0.0.1:8000/api/users/me/')
print(response.json())
```

---

## 📖 API Response Format

### Success Response
```json
{
    "data": { ... },
    "message": "Success"
}
```

### Error Response
```json
{
    "error": "Error message",
    "details": { ... }
}
```

---

## 🚦 Status Codes

- `200 OK` - Request successful
- `201 Created` - Resource created
- `400 Bad Request` - Invalid request data
- `401 Unauthorized` - Authentication required
- `403 Forbidden` - Permission denied
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

---

## 🔧 Configuration

### CORS Settings
The API allows requests from:
- `http://localhost:3000`
- `http://127.0.0.1:3000`
- `http://localhost:8000`
- `http://127.0.0.1:8000`

To add more origins, edit `settings.py`:
```python
CORS_ALLOWED_ORIGINS = [
    "http://your-frontend-url:port",
]
```

### Pagination
Default page size: 10 items per page

To change, edit `settings.py`:
```python
REST_FRAMEWORK = {
    'PAGE_SIZE': 20,  # Change to desired size
}
```

---

## 📝 Notes

- All POST requests require `Content-Type: application/json` header
- Timestamps are in ISO 8601 format
- All endpoints support JSON format
- The API is RESTful and follows REST conventions

---

## 🆘 Troubleshooting

### CORS Errors
If you get CORS errors, make sure your frontend origin is added to `CORS_ALLOWED_ORIGINS` in settings.py

### Authentication Errors
- Make sure you're logged in for protected endpoints
- Check if your session cookie is being sent

### 500 Errors
- Check Django logs: `logs/django.log`
- Verify all dependencies are installed
- Run migrations if needed

---

## 🎉 Ready to Use!

Your Django REST API is now ready! Visit:
- **API Root**: http://127.0.0.1:8000/api/
- **Browsable API**: http://127.0.0.1:8000/api/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Main App**: http://127.0.0.1:8000/

Happy coding! 🚀
