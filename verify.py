import os
import sys
import django

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'event_manager.settings')
django.setup()

from django.contrib.auth.models import User
from events.models import Event, Registration
from django.utils import timezone
import datetime

def verify():
    # 1. Create test users
    user1, _ = User.objects.get_or_create(username='test_student_1', email='student1@test.com')
    user2, _ = User.objects.get_or_create(username='test_student_2', email='student2@test.com')
    
    # 2. Create event with capacity 1
    event = Event.objects.create(
        title='Sample Art Workshop',
        description='Learn painting!',
        category='Arts',
        date=timezone.now().date() + datetime.timedelta(days=2),
        time=datetime.time(14, 0),
        location='Studio A',
        capacity=1
    )
    print(f"Created event: '{event.title}' with capacity {event.capacity}...")
    
    # 3. Register first user
    print(f"Is event full before registration? {event.is_full()}")
    reg1, _ = Registration.objects.get_or_create(user=user1, event=event)
    print(f"Registered user '{user1.username}'.")
    
    # 4. Check if event is full
    is_full = event.is_full()
    print(f"Is event full after 1 registration? {is_full}")
    
    if is_full:
        print("SUCCESS: Event successfully reported as full after reaching capacity.")
    else:
        print("ERROR: Event should be full but isn't.")

    print("\nVerification completed fully.")

if __name__ == '__main__':
    verify()
