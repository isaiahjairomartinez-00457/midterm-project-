from django.core.management.base import BaseCommand
from django.utils import timezone
from core.models import AutomationTask
from datetime import time

class Command(BaseCommand):
    help = 'Set up default automation tasks'

    def add_arguments(self, parser):
        parser.add_argument(
            '--force',
            action='store_true',
            help='Force creation even if tasks already exist',
        )

    def handle(self, *args, **options):
        force = options['force']
        
        self.stdout.write(
            self.style.SUCCESS('Setting up default automation tasks...')
        )

        # Default tasks to create
        default_tasks = [
            {
                'name': 'Daily Unmotivational Quotes',
                'task_type': 'unmotivational_daily',
                'schedule_time': time(9, 0),  # 9:00 AM
                'description': 'Generate daily unmotivational quotes with QR codes'
            },
            {
                'name': 'QR Code Cleanup',
                'task_type': 'qr_cleanup',
                'schedule_time': time(2, 0),  # 2:00 AM
                'description': 'Clean up old QR codes and files'
            },
            {
                'name': 'Daily Zodiac Updates',
                'task_type': 'zodiac_daily',
                'schedule_time': time(8, 0),  # 8:00 AM
                'description': 'Update daily zodiac information and ciphers'
            },
            {
                'name': 'Cipher Key Rotation',
                'task_type': 'cipher_rotation',
                'schedule_time': time(0, 0),  # Midnight
                'description': 'Rotate cipher keys for enhanced security'
            }
        ]

        created_count = 0
        updated_count = 0

        for task_data in default_tasks:
            task, created = AutomationTask.objects.get_or_create(
                task_type=task_data['task_type'],
                defaults={
                    'name': task_data['name'],
                    'schedule_time': task_data['schedule_time'],
                    'is_active': True,
                    'next_run': self._calculate_next_run(task_data['schedule_time'])
                }
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created: {task.name}')
                )
                created_count += 1
            elif force:
                # Update existing task
                task.name = task_data['name']
                task.schedule_time = task_data['schedule_time']
                task.is_active = True
                if not task.next_run:
                    task.next_run = self._calculate_next_run(task_data['schedule_time'])
                task.save()
                
                self.stdout.write(
                    self.style.WARNING(f'↻ Updated: {task.name}')
                )
                updated_count += 1
            else:
                self.stdout.write(
                    self.style.WARNING(f'⚠ Skipped (exists): {task.name}')
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'\nSetup complete! Created: {created_count}, Updated: {updated_count}'
            )
        )

        # Show next scheduled runs
        self.stdout.write('\nNext scheduled runs:')
        for task in AutomationTask.objects.filter(is_active=True).order_by('next_run'):
            if task.next_run:
                self.stdout.write(
                    f'  {task.name}: {task.next_run.strftime("%Y-%m-%d %H:%M")}'
                )

    def _calculate_next_run(self, schedule_time):
        """Calculate the next run time for a task"""
        now = timezone.now()
        next_run = now.replace(
            hour=schedule_time.hour,
            minute=schedule_time.minute,
            second=0,
            microsecond=0
        )
        
        # If the time has already passed today, schedule for tomorrow
        if next_run <= now:
            from datetime import timedelta
            next_run += timedelta(days=1)
        
        return next_run
