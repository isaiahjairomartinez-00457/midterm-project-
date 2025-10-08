#!/usr/bin/env python
"""
Simple scheduler script for automation tasks.
This can be run with cron (Linux/Mac) or Windows Task Scheduler.

Usage:
    python run_scheduler.py

For cron setup, add this line to your crontab:
    */5 * * * * cd /path/to/zodiac_system && python run_scheduler.py

For Windows Task Scheduler:
    - Create a new task
    - Set trigger to run every 5 minutes
    - Set action to run this script
"""

import os
import sys
import django
from pathlib import Path

# Add the project directory to Python path
project_dir = Path(__file__).parent
sys.path.insert(0, str(project_dir))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from django.core.management import call_command
from django.utils import timezone
import logging

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('automation.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def main():
    """Run the automation scheduler"""
    try:
        logger.info(f"Starting automation scheduler at {timezone.now()}")
        
        # Run the automation command
        call_command('run_automation')
        
        logger.info("Automation scheduler completed successfully")
        
    except Exception as e:
        logger.error(f"Automation scheduler failed: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    main()
