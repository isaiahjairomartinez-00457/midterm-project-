from django.db import migrations
from django.utils import timezone
from datetime import time

def clean_and_create_unmotivational_task(apps, schema_editor):
    # Get the models
    AutomationTask = apps.get_model('core', 'AutomationTask')
    
    # Delete all existing tasks
    AutomationTask.objects.all().delete()
    
    # Create only the unmotivational quotes task
    AutomationTask.objects.create(
        name='Daily Unmotivational Quotes',
        task_type='unmotivational_daily',
        is_active=True,
        schedule_time=time(9, 0)  # 9:00 AM
    )

def reverse_migration(apps, schema_editor):
    AutomationTask = apps.get_model('core', 'AutomationTask')
    AutomationTask.objects.all().delete()

class Migration(migrations.Migration):
    dependencies = [
        ('core', '0007_default_automation_tasks'),
    ]

    operations = [
        migrations.RunPython(clean_and_create_unmotivational_task, reverse_migration),
    ]