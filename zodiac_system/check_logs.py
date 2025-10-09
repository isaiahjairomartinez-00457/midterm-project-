"""
Check automation logs
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zodiac_system.settings')
django.setup()

from core.models import AutomationLog, QuoteHistory

print("=" * 70)
print("📊 Automation Logs (Most Recent 10)")
print("=" * 70)

logs = AutomationLog.objects.all().order_by('-timestamp')[:10]

if logs:
    for log in logs:
        timestamp = log.timestamp.strftime('%Y-%m-%d %H:%M:%S')
        level = log.level.upper()
        print(f"[{timestamp}] {level}: {log.message}")
else:
    print("No automation logs found.")

print("\n" + "=" * 70)
print("📝 Recent Quote History (Last 5)")
print("=" * 70)

quotes = QuoteHistory.objects.all().order_by('-generated_at')[:5]

if quotes:
    for quote in quotes:
        timestamp = quote.generated_at.strftime('%Y-%m-%d %H:%M:%S')
        automated = "🤖 AUTO" if quote.is_automated else "👤 MANUAL"
        user_email = quote.user.email if quote.user else "No user"
        print(f"[{timestamp}] {automated} | {user_email}")
        print(f"  Quote: {quote.phrase[:60]}...")
        print(f"  QR: {quote.qr_code_path}")
        print()
else:
    print("No quotes found in history.")

print("=" * 70)
print(f"Total Automation Logs: {AutomationLog.objects.count()}")
print(f"Total Quotes: {QuoteHistory.objects.count()}")
print("=" * 70)
