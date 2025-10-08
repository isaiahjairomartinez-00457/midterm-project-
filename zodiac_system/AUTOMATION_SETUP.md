# Automation Setup Guide

This guide explains how to set up and use the automation features for unmotivational quotes with QR codes.

## Features

✅ **Automated Unmotivational Quotes**: Generate quotes from ZenQuotes API with QR codes  
✅ **Scheduled Tasks**: Run automation tasks at specific times  
✅ **Manual Triggers**: Run tasks on-demand via web interface  
✅ **Quote History**: Track all generated quotes  
✅ **Automation Logs**: Monitor task execution and errors  
✅ **API Endpoints**: Programmatic access to automation features  

## Quick Start

### 1. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 2. Set Up Default Automation Tasks

```bash
python manage.py setup_automation
```

This creates the following default tasks:
- **Daily Unmotivational Quotes** (9:00 AM daily)
- **QR Code Cleanup** (2:00 AM daily) 
- **Daily Zodiac Updates** (8:00 AM daily)
- **Cipher Key Rotation** (Midnight daily)

### 3. Test Manual Execution

```bash
# Run all due tasks
python manage.py run_automation

# Run specific task type
python manage.py run_automation --task-type unmotivational_daily

# Run specific task by ID
python manage.py run_automation --task-id 1

# Dry run (see what would be executed)
python manage.py run_automation --dry-run
```

## Web Interface

### Automation Dashboard
Visit `/automation/` to access the automation dashboard with:
- Task management and status
- Manual task execution
- Quote history
- Automation logs
- Quick actions

### API Endpoints

#### Generate Quote
```bash
POST /api/automation/generate-quote/
```
Generates a new unmotivational quote with QR code.

#### Trigger Task
```bash
POST /api/automation/trigger/
Content-Type: application/json

{
    "task_id": 1
}
# OR
{
    "task_type": "unmotivational_daily"
}
```

#### Get Status
```bash
GET /api/automation/status/
```
Returns automation system status and recent logs.

## Scheduling

### Option 1: Cron (Linux/Mac)

Add to crontab (`crontab -e`):
```bash
# Run every 5 minutes
*/5 * * * * cd /path/to/zodiac_system && python run_scheduler.py

# Run daily at 9 AM
0 9 * * * cd /path/to/zodiac_system && python run_automation --task-type unmotivational_daily
```

### Option 2: Windows Task Scheduler

1. Open Task Scheduler
2. Create Basic Task
3. Set trigger to "Daily" or "At startup"
4. Set action to run `python run_scheduler.py`
5. Set working directory to your project folder

### Option 3: Systemd Service (Linux)

Create `/etc/systemd/system/zodiac-automation.service`:
```ini
[Unit]
Description=Zodiac System Automation
After=network.target

[Service]
Type=oneshot
User=your-user
WorkingDirectory=/path/to/zodiac_system
ExecStart=/usr/bin/python3 run_scheduler.py
```

Create timer `/etc/systemd/system/zodiac-automation.timer`:
```ini
[Unit]
Description=Run Zodiac Automation every 5 minutes

[Timer]
OnCalendar=*:0/5
Persistent=true

[Install]
WantedBy=timers.target
```

Enable and start:
```bash
sudo systemctl enable zodiac-automation.timer
sudo systemctl start zodiac-automation.timer
```

## Configuration

### Task Types

- `unmotivational_daily`: Generate daily unmotivational quotes
- `qr_cleanup`: Clean up old QR codes (older than 7 days)
- `zodiac_daily`: Update daily zodiac information
- `cipher_rotation`: Rotate cipher keys

### Customizing Schedule Times

Update task schedule times in the Django admin or via Python:

```python
from core.models import AutomationTask
from datetime import time

task = AutomationTask.objects.get(task_type='unmotivational_daily')
task.schedule_time = time(10, 30)  # 10:30 AM
task.save()
```

## Monitoring

### Logs
- Automation logs are stored in the database
- File logs are written to `automation.log`
- View logs in the web interface at `/automation/`

### Status Monitoring
- Check task status via web interface
- Use API endpoint `/api/automation/status/` for programmatic monitoring
- Set up alerts for failed tasks

## Troubleshooting

### Common Issues

1. **Tasks not running**: Check if tasks are active and scheduled
2. **API errors**: Verify ZenQuotes API is accessible
3. **QR code generation fails**: Check file permissions for media directory
4. **Database errors**: Run migrations and check database connectivity

### Debug Mode

Run with verbose output:
```bash
python manage.py run_automation --verbosity=2
```

### Manual Testing

Test individual components:
```bash
# Test quote generation
python manage.py shell
>>> from core.utils.unmotivational import get_unmotivational
>>> print(get_unmotivational())

# Test QR generation
>>> from core.utils.qrcode_gen import generate_qr
>>> generate_qr("Test quote", "test")
```

## Advanced Usage

### Custom Task Types

Add new task types by:
1. Adding to `TASK_TYPES` in `models.py`
2. Implementing logic in `execute_automation_task()` in `views.py`
3. Creating management command if needed

### Integration with External Services

The automation system can be extended to:
- Send quotes via email
- Post to social media
- Integrate with messaging platforms
- Trigger webhooks

### Scaling

For high-volume usage:
- Use Redis for task queuing
- Implement Celery for distributed task processing
- Add database connection pooling
- Use CDN for QR code delivery

## Support

For issues or questions:
1. Check the automation logs
2. Review the troubleshooting section
3. Test with dry-run mode
4. Check Django logs for errors
