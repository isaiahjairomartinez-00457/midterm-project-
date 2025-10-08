from django.db import migrations
from django.utils import timezone
from datetime import time

def create_default_tasks(apps, schema_editor):
    AutomationTask = apps.get_model('core', 'AutomationTask')
    
    # Create default tasks if they don't exist
    default_tasks = [
        {
            'name': 'Daily Unmotivational Quotes',
            'task_type': 'unmotivational_daily',
            'schedule_time': time(9, 0),  # 9:00 AM
            'is_active': True
        },
        {
            'name': 'Daily Zodiac Updates',
            'task_type': 'zodiac_daily',
            'schedule_time': time(0, 0),  # Midnight
            'is_active': True
        },
        {
            'name': 'QR Code Cleanup',
            'task_type': 'qr_cleanup',
            'schedule_time': time(3, 0),  # 3:00 AM
            'is_active': True
        },
        {
            'name': 'Daily Cipher Rotation',
            'task_type': 'cipher_rotation',
            'schedule_time': time(1, 0),  # 1:00 AM
            'is_active': True
        }
    ]
    
    for task in default_tasks:
        AutomationTask.objects.get_or_create(
            task_type=task['task_type'],
            defaults={
                'name': task['name'],
                'schedule_time': task['schedule_time'],
                'is_active': task['is_active']
            }
        )

def remove_default_tasks(apps, schema_editor):
    AutomationTask = apps.get_model('core', 'AutomationTask')
    AutomationTask.objects.all().delete()

class Migration(migrations.Migration):
    dependencies = [
        ('core', '0006_remove_auth_models'),
    ]

    operations = [
        migrations.RunPython(create_default_tasks, remove_default_tasks),
    ]