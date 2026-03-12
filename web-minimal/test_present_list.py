import requests
from datetime import datetime

# Get attendance from Node server
response = requests.get('http://localhost:5000/api/attendance')
records = response.json()

# Filter for today
today = datetime.now().strftime('%Y-%m-%d')
presentToday = [r for r in records if r.get('date') == today]

print('Present List Check:')
print('=' * 60)
print('Total records:', len(records))
print('Today date:', today)
print('Present today:', len(presentToday))
print()

if not presentToday:
    print('Status: NO DATA')
    print('Would show: <p class="empty">No attendance marked for today</p>')
else:
    print('Status: DATA FOUND')
    print('Would render:')
    print()
    
    # Reverse the list like the JavaScript does
    for i, record in enumerate(reversed(presentToday), 1):
        print(f'{i}. {record.get("name")} - {record.get("date")} at {record.get("time")} (ID: {record.get("id")})')
    
    print()
    print(f'Total items to render: {len(presentToday)}')
