from django.core.management.base import BaseCommand
from django.utils import timezone
from core.models import AutomationTask, AutomationLog
from core.views import execute_automation_task
import logging

logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Run scheduled automation tasks'

    def add_arguments(self, parser):
        parser.add_argument(
            '--task-type',
            type=str,
            help='Run specific task type (unmotivational_daily, qr_cleanup, etc.)',
        )
        parser.add_argument(
            '--task-id',
            type=int,
            help='Run specific task by ID',
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Show what would be executed without running',
        )

    def handle(self, *args, **options):
        now = timezone.now()
        dry_run = options['dry_run']
        task_type = options.get('task_type')
        task_id = options.get('task_id')

        self.stdout.write(
            self.style.SUCCESS(f'Starting automation at {now.strftime("%Y-%m-%d %H:%M:%S")}')
        )

        # Get tasks to run
        if task_id:
            tasks = AutomationTask.objects.filter(id=task_id, is_active=True)
        elif task_type:
            tasks = AutomationTask.objects.filter(task_type=task_type, is_active=True)
        else:
            # Run all active tasks that are due
            tasks = AutomationTask.objects.filter(
                is_active=True,
                next_run__lte=now
            )

        if not tasks.exists():
            self.stdout.write(
                self.style.WARNING('No tasks found to execute')
            )
            return

        for task in tasks:
            self.stdout.write(f'Processing task: {task.name} ({task.task_type})')
            
            if dry_run:
                self.stdout.write(
                    self.style.WARNING(f'[DRY RUN] Would execute: {task.name}')
                )
                continue

            try:
                # Execute the task
                result = execute_automation_task(task)
                
                # Update next run time based on task type
                self._update_next_run(task, now)
                
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Successfully executed: {task.name}')
                )
                
                if result:
                    self.stdout.write(f'  Result: {result}')
                    
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'✗ Failed to execute {task.name}: {str(e)}')
                )
                
                # Log the error
                AutomationLog.objects.create(
                    task=task,
                    level='error',
                    message=f'Command execution failed: {str(e)}'
                )

        self.stdout.write(
            self.style.SUCCESS(f'Automation completed at {timezone.now().strftime("%Y-%m-%d %H:%M:%S")}')
        )

    def _update_next_run(self, task, now):
        """Update the next run time for a task based on its type"""
        from datetime import timedelta
        
        if task.task_type == 'unmotivational_daily':
            # Run daily at the scheduled time
            next_run = now + timedelta(days=1)
            next_run = next_run.replace(
                hour=task.schedule_time.hour,
                minute=task.schedule_time.minute,
                second=0,
                microsecond=0
            )
        elif task.task_type == 'qr_cleanup':
            # Run weekly
            next_run = now + timedelta(days=7)
        else:
            # Default: run daily
            next_run = now + timedelta(days=1)
        
        task.next_run = next_run
        task.save()
        
        self.stdout.write(f'  Next run scheduled for: {next_run.strftime("%Y-%m-%d %H:%M:%S")}')
