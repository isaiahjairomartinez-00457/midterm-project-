from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.contrib import messages
from datetime import time, datetime, timedelta
from django.utils import timezone
from django.contrib.auth.models import User
from django.core.mail import send_mail, EmailMessage
from django.conf import settings
import os

def calculate_next_run(task, last_run=None):
    """Calculate the next run time for a task based on its schedule."""
    if last_run is None:
        last_run = timezone.now()
    
    # Run at scheduled time tomorrow
    next_run = timezone.datetime.combine(
        last_run.date() + timedelta(days=1),
        task.schedule_time
    )
    
    return timezone.make_aware(next_run) if timezone.is_naive(next_run) else next_run
from django.contrib.auth import login, logout, authenticate
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

# social_django helper and exception
from social_django import views as social_views
from social_core.exceptions import AuthMissingParameter

# Error Handlers
def handler404(request, exception):
    context = {
        'error_code': '404',
        'error_message': 'Page not found',
        'home_url': '/',
        'admin_url': '/admin/'
    }
    return render(request, 'core/templates/error.html', context, status=404)

def handler500(request):
    context = {
        'error_code': '500',
        'error_message': 'Server error',
        'home_url': '/',
        'admin_url': '/admin/'
    }
    return render(request, 'core/templates/error.html', context, status=500)

def handler403(request, exception):
    context = {
        'error_code': '403',
        'error_message': 'Access forbidden',
        'home_url': '/',
        'admin_url': '/admin/'
    }
    return render(request, 'core/templates/error.html', context, status=403)
from .models import AutomationTask, QuoteHistory, AutomationLog
from .utils.unmotivational import get_unmotivational
from .utils.ciphers import atbash_encrypt, caesar_encrypt, vigenere_encrypt
from .utils.qrcode_gen import generate_qr
from .utils.zodiac_calculator import get_zodiac_sign, get_zodiac_info, get_zodiac_compatibility
import json

def dashboard(request):
    # Get the section to display from URL parameter
    section = request.GET.get('section', 'overview')
    
    now = timezone.now()
    context = {
        "current_date": now.strftime("%B %d, %Y"),
        "section": section
    }
    
    # Add user profile information if authenticated
    if request.user.is_authenticated:
        # Get social auth extra data (Google profile info)
        try:
            from social_django.models import UserSocialAuth
            social_auth = UserSocialAuth.objects.filter(user=request.user, provider='google-oauth2').first()
            if social_auth and social_auth.extra_data:
                context.update({
                    "user_picture": social_auth.extra_data.get('picture'),
                    "user_full_name": social_auth.extra_data.get('name'),
                })
        except Exception:
            pass
    
    # Add section-specific data
    if section == 'overview':
        # Show overview with welcome message and feature cards
        pass
    
    elif section == 'cipher_tools':
        # Show cipher tools overview
        phrase = get_unmotivational()
        context.update({"phrase": phrase})
    
    elif section == 'unmotivational':
        # Show unmotivational quotes
        phrase = get_unmotivational()
        context.update({"phrase": phrase})
    
    elif section == 'qrcode':
        # Show QR code generator
        pass
    
    elif section == 'automation':
        # Show automation status
        automation_status = {
            "daily_quotes": True,
            "last_update": now.strftime("%Y-%m-%d %H:%M")
        }
        context.update({"automation_status": automation_status})
    
    return render(request, "dashboard.html", context)

def zodiac_calculator(request):
    # Get current date for default zodiac calculation
    now = timezone.now()
    current_month = now.month
    current_day = now.day
    
    # Handle birthday form submission
    if request.method == 'POST':
        try:
            month = int(request.POST.get('month', current_month))
            day = int(request.POST.get('day', current_day))
            if 1 <= month <= 12 and 1 <= day <= 31:
                current_month = month
                current_day = day
        except (ValueError, TypeError):
            pass  # Use default values if form data is invalid
    
    # Get zodiac information
    zodiac_sign = get_zodiac_sign(current_month, current_day)
    zodiac_info = get_zodiac_info(zodiac_sign)
    
    # Generate zodiac-specific encrypted message
    zodiac_message = f"Your {zodiac_sign} energy is {zodiac_info['traits'][0].lower()} today!"
    zodiac_encrypted = vigenere_encrypt(zodiac_message, zodiac_sign.upper())
    zodiac_qr = generate_qr(zodiac_encrypted, f"zodiac_{zodiac_sign.lower()}")
    
    context = {
        "zodiac_sign": zodiac_sign,
        "zodiac_info": zodiac_info,
        "zodiac_message": zodiac_message,
        "zodiac_encrypted": zodiac_encrypted,
        "zodiac_qr": zodiac_qr,
        "selected_month": current_month,
        "selected_day": current_day,
        "current_date": now.strftime("%B %d, %Y")
    }
    
    return render(request, "zodiac_calculator.html", context)

def cipher_tools(request):
    if request.method == 'POST':
        text = request.POST.get('text', '')
        cipher_type = request.POST.get('cipher_type', 'atbash')
        action = request.POST.get('action', 'encrypt')
        
        if action == 'encrypt':
            if cipher_type == 'atbash':
                result = atbash_encrypt(text)
            elif cipher_type == 'caesar':
                shift = int(request.POST.get('shift', 3))
                result = caesar_encrypt(text, shift)
            elif cipher_type == 'vigenere':
                key = request.POST.get('key', 'KEY')
                result = vigenere_encrypt(text, key)
            
            qr_path = generate_qr(result, f"{cipher_type}_encrypted")
            return render(request, 'cipher_tools.html', {
                'original_text': text,
                'result_text': result,
                'cipher_type': cipher_type,
                'action': action,
                'qr_path': qr_path,
                'shift': request.POST.get('shift', 3),
                'key': request.POST.get('key', 'KEY')
            })
        else:  # decrypt
            if cipher_type == 'atbash':
                result = atbash_encrypt(text)  # Atbash is symmetric
            elif cipher_type == 'caesar':
                shift = int(request.POST.get('shift', 3))
                result = caesar_encrypt(text, -shift)  # Reverse shift for decryption
            elif cipher_type == 'vigenere':
                key = request.POST.get('key', 'KEY')
                result = vigenere_encrypt(text, key)  # Vigenere decryption is same as encryption with reverse key
            
            qr_path = generate_qr(result, f"{cipher_type}_decrypted")
            return render(request, 'cipher_tools.html', {
                'original_text': text,
                'result_text': result,
                'cipher_type': cipher_type,
                'action': action,
                'qr_path': qr_path,
                'shift': request.POST.get('shift', 3),
                'key': request.POST.get('key', 'KEY')
            })
    
    return render(request, 'cipher_tools.html', {
        'cipher_type': 'atbash',
        'action': 'encrypt',
        'shift': 3,
        'key': 'KEY'
    })

def atbash_tool(request):
    if request.method == 'POST':
        text = request.POST.get('text', '')
        encrypted = atbash_encrypt(text)
        qr_path = generate_qr(encrypted, "atbash_custom")
        return render(request, "cipher_tool.html", {
            "cipher_type": "Atbash",
            "original_text": text,
            "encrypted_text": encrypted,
            "qr_path": qr_path
        })
    return render(request, "cipher_tool.html", {"cipher_type": "Atbash"})

def caesar_tool(request):
    if request.method == 'POST':
        text = request.POST.get('text', '')
        shift = int(request.POST.get('shift', 3))
        encrypted = caesar_encrypt(text, shift)
        qr_path = generate_qr(encrypted, "caesar_custom")
        return render(request, "cipher_tool.html", {
            "cipher_type": "Caesar",
            "original_text": text,
            "encrypted_text": encrypted,
            "qr_path": qr_path,
            "shift": shift
        })
    return render(request, "cipher_tool.html", {"cipher_type": "Caesar"})

def vigenere_tool(request):
    if request.method == 'POST':
        text = request.POST.get('text', '')
        key = request.POST.get('key', 'ZODIAC')
        encrypted = vigenere_encrypt(text, key)
        qr_path = generate_qr(encrypted, "vigenere_custom")
        return render(request, "cipher_tool.html", {
            "cipher_type": "Vigenere",
            "original_text": text,
            "encrypted_text": encrypted,
            "qr_path": qr_path,
            "key": key
        })
    return render(request, "cipher_tool.html", {"cipher_type": "Vigenere"})

def unmotivational_api(request):
    phrase = get_unmotivational()
    
    if request.method == 'POST':
        # Generate QR code for custom text
        custom_text = request.POST.get('text', phrase)
        filename = request.POST.get('filename', 'unmotivational_qr')
        qr_path = generate_qr(custom_text, filename)
        return render(request, "unmotivational.html", {
            "phrase": phrase,
            "custom_text": custom_text,
            "qr_path": qr_path,
            "filename": filename
        })
    
    if request.headers.get('Accept') == 'application/json':
        return JsonResponse({"phrase": phrase})
    
    # Generate QR for the phrase
    qr_path = generate_qr(phrase, "unmotivational_quote")
    return render(request, "unmotivational.html", {
        "phrase": phrase,
        "qr_path": qr_path
    })

def qrcode_generator(request):
    if request.method == 'POST':
        text = request.POST.get('text', '')
        filename = request.POST.get('filename', 'qrcode')
        qr_path = generate_qr(text, filename)
        return render(request, "qrcode_generator.html", {
            "text": text,
            "filename": filename,
            "qr_path": qr_path
        })
    return render(request, "qrcode_generator.html")

def automation(request):
    # Get all tasks but only show unmotivational tasks in template
    tasks = AutomationTask.objects.all()
    
    # Get statistics
    stats = {
        'total_quotes': QuoteHistory.objects.count(),
        'automated_quotes': QuoteHistory.objects.filter(is_automated=True).count(),
        'active_tasks': tasks.filter(task_type='unmotivational_daily', is_active=True).count(),
        'total_tasks': tasks.filter(task_type='unmotivational_daily').count()
    }
    
    # Get recent quotes and logs
    recent_quotes = QuoteHistory.objects.filter(is_automated=True).order_by('-generated_at')[:10]
    recent_logs = AutomationLog.objects.filter(task__task_type='unmotivational_daily').order_by('-timestamp')[:10]

    # Ensure there's at least one unmotivational task
    if not AutomationTask.objects.filter(task_type='unmotivational_daily').exists():
        AutomationTask.objects.create(
            name='Daily Unmotivational Quotes',
            task_type='unmotivational_daily',
            schedule_time=time(9, 0),
            is_active=True
        )

    # Get all automation tasks
    tasks = AutomationTask.objects.all()
    
    # Get recent history
    recent_quotes = QuoteHistory.objects.filter(is_automated=True)[:10]
    recent_logs = AutomationLog.objects.all()[:10]
    
    # Calculate statistics
    stats = {
        'total_quotes': QuoteHistory.objects.count(),
        'automated_quotes': QuoteHistory.objects.filter(is_automated=True).count(),
        'active_tasks': tasks.filter(is_active=True).count(),
        'total_qr_codes': QuoteHistory.objects.exclude(qr_code_path='').count()
    }
    
    # Group tasks by category
    task_categories = {
        'content': ['unmotivational_daily']
    }
    
    categorized_tasks = {}
    for category, task_types in task_categories.items():
        categorized_tasks[category] = tasks.filter(task_type__in=task_types)
    
    context = {
        'tasks': tasks,
        'recent_quotes': recent_quotes,
        'recent_logs': recent_logs,
        'total_quotes': stats['total_quotes'],
        'automated_quotes': stats['automated_quotes'],
        'active_tasks': stats['active_tasks'],
        'total_qr_codes': stats['total_qr_codes'],
        'categorized_tasks': categorized_tasks
    }
    
    return render(request, "automation.html", context)


def is_admin_user(user):
    return user.is_authenticated and (user.is_staff or user.is_superuser)


def login_view(request):
    try:
        # If already authenticated, redirect to dashboard
        if request.user.is_authenticated:
            return redirect('dashboard')
            
        if request.method == 'POST':
            username_or_email = request.POST.get('username', '').strip()
            password = request.POST.get('password', '').strip()
            
            if not username_or_email or not password:
                messages.error(request, 'Username/Email and password are required')
                return render(request, 'login.html')

            # Try to authenticate with username first
            user = authenticate(request, username=username_or_email, password=password)
            
            # If authentication failed, try with email
            if user is None:
                try:
                    # Find user by email
                    user_obj = User.objects.get(email=username_or_email)
                    # Authenticate with the username
                    user = authenticate(request, username=user_obj.username, password=password)
                except User.DoesNotExist:
                    pass
            
            if user is None:
                messages.error(request, 'Invalid username/email or password')
                return render(request, 'login.html')

            # Log the user in with explicit backend
            user.backend = 'django.contrib.auth.backends.ModelBackend'
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            next_url = request.GET.get('next') or request.POST.get('next') or 'dashboard'
            return redirect(next_url)
    except Exception as e:
        messages.error(request, f'An error occurred during login: {str(e)}')
    return render(request, 'login.html')


def register_view(request):
    """Handle user registration"""
    try:
        # If already authenticated, redirect to dashboard
        if request.user.is_authenticated:
            return redirect('dashboard')
            
        if request.method == 'POST':
            username = request.POST.get('username', '').strip()
            email = request.POST.get('email', '').strip()
            password1 = request.POST.get('password1', '').strip()
            password2 = request.POST.get('password2', '').strip()
            
            # Validation
            if not username or not email or not password1 or not password2:
                messages.error(request, 'All fields are required')
                return render(request, 'register_new.html')
            
            if password1 != password2:
                messages.error(request, 'Passwords do not match')
                return render(request, 'register_new.html')
            
            if len(password1) < 8:
                messages.error(request, 'Password must be at least 8 characters long')
                return render(request, 'register_new.html')
            
            # Check if username already exists
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists')
                return render(request, 'register_new.html')
            
            # Check if email already exists
            if User.objects.filter(email=email).exists():
                messages.error(request, 'Email already registered')
                return render(request, 'register_new.html')
            
            # Create user
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1
            )
            user.is_active = True
            user.save()
            
            # Log the user in with explicit backend
            # Use Django's ModelBackend since this is a traditional registration
            user.backend = 'django.contrib.auth.backends.ModelBackend'
            login(request, user)
            messages.success(request, f'Welcome {username}! Your account has been created successfully.')
            return redirect('dashboard')
            
    except Exception as e:
        messages.error(request, f'An error occurred during registration: {str(e)}')
    
    return render(request, 'register_new.html')


def logout_view(request):
    try:
        logout(request)
    except Exception as e:
        # Log the exception to server logs but don't expose details to end user
        print(f"Logout error: {e}")
        messages.error(request, 'An error occurred while logging out')
        # Redirect to dashboard even if logout had an issue so user isn't stranded
        return redirect('dashboard')

    # On successful logout, send user back to the dashboard (main site)
    messages.success(request, 'You have been logged out.')
    return redirect('dashboard')


@require_http_methods(["GET", "POST"])
def admin_logout_redirect(request):
    """Logout helper intended for admin users and redirects to the admin login page.

    This will attempt to log the user out, handle errors gracefully, and then
    redirect to the Django admin page so administrators can sign back in.
    """
    try:
        logout(request)
    except Exception as e:
        print(f"Admin logout error: {e}")
        messages.error(request, 'An error occurred while logging out (admin)')
        return redirect('/admin/')

    messages.success(request, 'You have been logged out (admin).')
    return redirect('/admin/')

def unmotivational_view(request):
    # Get phrase from API
    phrase = get_unmotivational()

    # Generate QR code for the phrase
    qr_path = generate_qr(phrase, "unmotivational")

    return render(request, "unmotivational.html", {
        "phrase": phrase,
        "qr_path": qr_path
    })

# API Endpoints for Automation
@csrf_exempt
@require_http_methods(["POST"])
def trigger_automation(request):
    """Trigger the unmotivational quotes task manually"""
    try:
        data = json.loads(request.body)
        task_id = data.get('task_id')
        
        # Get the task
        task = get_object_or_404(AutomationTask, id=task_id)
        
        if not task.is_active:
            return JsonResponse({'error': 'Task is not active'}, status=400)
        
        if task.task_type != 'unmotivational_daily':
            return JsonResponse({'error': 'Invalid task type'}, status=400)
        
        # Execute the task
        result = execute_automation_task(task)
        
        # Return task-specific success response
        response_data = {
            'success': True,
            'message': f'Task {task.name} executed successfully',
            'result': result,
            'task': {
                'id': task.id,
                'name': task.name,
                'type': task.task_type,
                'last_run': task.last_run.isoformat() if task.last_run else None,
                'next_run': task.next_run.isoformat() if task.next_run else None
            }
        }
        
        # Add task-specific data to response
        if task.task_type == 'unmotivational_daily':
            response_data['quote'] = result.get('quote')
            response_data['qr_path'] = result.get('qr_path')
        elif task.task_type == 'zodiac_hourly':
            response_data['zodiac'] = result.get('zodiac')
            response_data['compatibility'] = result.get('compatibility')
        elif task.task_type == 'cipher_rotation':
            response_data['new_keys'] = {
                'caesar': result.get('caesar_shift'),
                'vigenere': result.get('vigenere_key')
            }
        
        return JsonResponse(response_data)
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["GET"])
def automation_status(request):
    """Get status of unmotivational quotes automation"""
    try:
        now = timezone.now()
        tasks = AutomationTask.objects.filter(task_type='unmotivational_daily')
        recent_logs = AutomationLog.objects.filter(
            task__task_type='unmotivational_daily'
        ).order_by('-timestamp')[:10]
        
        # Calculate relevant statistics
        task_stats = {
            'total_quotes': QuoteHistory.objects.count(),
            'automated_quotes': QuoteHistory.objects.filter(is_automated=True).count(),
            'active_tasks': tasks.filter(is_active=True).count(),
            'success_rate': (
                AutomationLog.objects.filter(level='success').count() /
                max(AutomationLog.objects.filter().count(), 1)
            ) * 100
        }
        
        # Get feature-specific statistics
        feature_stats = {
            'quotes': {
                'total': QuoteHistory.objects.count(),
                'automated': QuoteHistory.objects.filter(is_automated=True).count(),
                'last_generated': QuoteHistory.objects.latest('generated_at').generated_at.isoformat() if QuoteHistory.objects.exists() else None
            },
            'qr_codes': {
                'total': QuoteHistory.objects.exclude(qr_code_path='').count(),
                'pending': QuoteHistory.objects.filter(qr_code_path='').count()
            }
        }
        
        # Get detailed task information
        task_details = [
            {
                'id': task.id,
                'name': task.name,
                'type': task.task_type,
                'is_active': task.is_active,
                'schedule_time': task.schedule_time.strftime('%H:%M'),
                'last_run': task.last_run.isoformat() if task.last_run else None,
                'next_run': task.next_run.isoformat() if task.next_run else None,
                'success_rate': (
                    AutomationLog.objects.filter(task=task, level='success').count() /
                    max(AutomationLog.objects.filter(task=task).count(), 1)
                ) * 100
            } for task in tasks
        ]
        
        # Compile status response
        status_data = {
            'timestamp': now.isoformat(),
            'task_stats': task_stats,
            'feature_stats': feature_stats,
            'tasks': task_details,
            'recent_logs': [
                {
                    'task': log.task.name,
                    'type': log.task.task_type,
                    'level': log.level,
                    'message': log.message,
                    'timestamp': log.timestamp.isoformat()
                } for log in recent_logs
            ]
        }
        
        return JsonResponse(status_data)
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
@require_http_methods(["POST"])
def generate_automated_quote(request):
    """Generate a new unmotivational quote with QR code and send via email"""
    try:
        # Get quote from API
        phrase = get_unmotivational()
        
        # Generate QR code
        qr_filename = f"unmotivational_auto_{timezone.now().strftime('%Y%m%d_%H%M%S')}"
        qr_path = generate_qr(phrase, qr_filename)
        
        # Save to history
        task = AutomationTask.objects.filter(task_type='unmotivational_daily').first()
        quote_record = QuoteHistory.objects.create(
            quote_text=phrase,
            qr_code_path=qr_path,
            task=task,
            is_automated=True
        )
        
        # Send email to user
        email_sent = False
        if request.user.is_authenticated and request.user.email:
            try:
                # Prepare email
                subject = '🎯 Your Daily Unmotivational Quote'
                message = f"""
Hello {request.user.get_full_name() or request.user.username},

Here's your daily dose of unmotivational wisdom:

📜 Quote: {phrase}

This quote was generated on {timezone.now().strftime('%B %d, %Y at %I:%M %p')}

A QR code with this quote has been generated and is attached to this email.

---
AstroCrypt Security System
Unmotivational Quote Automation
                """
                
                from_email = settings.DEFAULT_FROM_EMAIL
                recipient_list = [request.user.email]
                
                # Create email with attachment
                email = EmailMessage(
                    subject=subject,
                    body=message,
                    from_email=from_email,
                    to=recipient_list,
                )
                
                # Attach QR code image
                qr_full_path = os.path.join(settings.MEDIA_ROOT, qr_path)
                if os.path.exists(qr_full_path):
                    with open(qr_full_path, 'rb') as f:
                        email.attach(f'{qr_filename}.png', f.read(), 'image/png')
                
                # Send email
                email.send(fail_silently=False)
                email_sent = True
                
                # Log success
                if task:
                    AutomationLog.objects.create(
                        task=task,
                        level='success',
                        message=f'Generated and emailed quote to {request.user.email}: {phrase[:50]}...'
                    )
                
            except Exception as email_error:
                # Log email error but don't fail the request
                if task:
                    AutomationLog.objects.create(
                        task=task,
                        level='warning',
                        message=f'Quote generated but email failed: {str(email_error)}'
                    )
        else:
            # Log that user has no email
            if task:
                AutomationLog.objects.create(
                    task=task,
                    level='info',
                    message=f'Generated quote but user has no email address'
                )
        
        return JsonResponse({
            'success': True,
            'quote': phrase,
            'qr_path': qr_path,
            'quote_id': quote_record.id,
            'generated_at': quote_record.generated_at.isoformat(),
            'email_sent': email_sent,
            'email_address': request.user.email if request.user.is_authenticated else None
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def execute_automation_task(task):
    """Execute the unmotivational quotes task"""
    try:
        # Update task timing
        task.last_run = timezone.now()
        task.next_run = calculate_next_run(task)
        
        result = {}
        
        # Generate unmotivational quote
        phrase = get_unmotivational()
        qr_path = generate_qr(phrase, f"unmotivational_auto_{timezone.now().strftime('%Y%m%d_%H%M%S')}")
        
        quote_record = QuoteHistory.objects.create(
            quote_text=phrase,
            qr_code_path=qr_path,
            task=task,
            is_automated=True
        )
        
        result = {
            'quote': phrase,
            'qr_path': qr_path,
            'quote_id': quote_record.id
        }
        log_message = f'Generated quote: {phrase[:50]}...'
        
        # Update task timing and log
        task.save()
        
        AutomationLog.objects.create(
            task=task,
            level='success',
            message=log_message
        )
        
        return result
            
    except Exception as e:
        AutomationLog.objects.create(
            task=task,
            level='error',
            message=f'Error executing task: {str(e)}'
        )
        raise e

def google_login(request):
    """Start the social-auth Google flow and preserve next param."""
    return social_views.auth(request, 'google-oauth2')

def social_complete_wrapper(request, backend):
    """Wrapper around social auth complete to validate state and handle errors."""
    try:
        return social_views.complete(request, backend)
    except AuthMissingParameter:
        messages.error(request, 'Authentication failed - missing parameter')
        return redirect('/admin/login/')

