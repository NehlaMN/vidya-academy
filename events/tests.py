from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Event, Registration
import datetime

class EventRegistrationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.client = Client()
        self.client.login(username='testuser', password='password123')
        self.event = Event.objects.create(
            title='Test Event',
            description='Test Description',
            category='Other',
            date=datetime.date.today() + datetime.timedelta(days=1),
            time=datetime.time(10, 0),
            location='Test Location',
            capacity=2
        )

    def test_register_event(self):
        url = reverse('register_event', args=[self.event.id])
        response = self.client.post(url, {
            'name': 'Test User',
            'college_id': '12345',
            'college_mail': 'test@college.edu',
            'semester': '5th',
            'department': 'CS'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Registration.objects.filter(user=self.user, event=self.event).exists())
        self.assertEqual(self.event.registration_set.count(), 1)

    def test_unregister_event(self):
        # First register
        Registration.objects.create(
            user=self.user,
            event=self.event,
            name='Test User',
            college_id='12345',
            college_mail='test@college.edu',
            semester='5th',
            department='CS'
        )
        self.assertEqual(self.event.registration_set.count(), 1)

        # Then unregister
        url = reverse('unregister_event', args=[self.event.id])
        response = self.client.post(url)
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Registration.objects.filter(user=self.user, event=self.event).exists())
        self.assertEqual(self.event.registration_set.count(), 0)

    def test_cannot_register_full_event(self):
        # Fill the event
        self.event.capacity = 0
        self.event.save()
        
        url = reverse('register_event', args=[self.event.id])
        response = self.client.post(url, {
            'name': 'Test User',
            'college_id': '12345',
            'college_mail': 'test@college.edu',
            'semester': '5th',
            'department': 'CS'
        })
        self.assertFalse(Registration.objects.filter(user=self.user, event=self.event).exists())

    def test_results_visibility(self):
        # Create a past event
        past_event = Event.objects.create(
            title='Past Event',
            description='Past Description',
            category='Arts',
            date=datetime.date.today() - datetime.timedelta(days=1),
            time=datetime.time(10, 0),
            location='Past Location',
            capacity=10,
            results_summary='Winner is John Doe',
            winners='John Doe',
            is_published=True
        )
        
        # Check past events list
        url = reverse('past_events')
        response = self.client.get(url)
        self.assertContains(response, 'Past Event')
        self.assertContains(response, 'John Doe')
        
        # Check event detail
        url = reverse('event_detail', args=[past_event.id])
        response = self.client.get(url)
        self.assertContains(response, 'Winner is John Doe')
        self.assertContains(response, 'Registration for this event has ended')

    def test_unpublished_results_hidden(self):
        # Create a past event but not published
        past_event = Event.objects.create(
            title='Unpublished Event',
            description='Description',
            category='Sports',
            date=datetime.date.today() - datetime.timedelta(days=1),
            time=datetime.time(10, 0),
            location='Location',
            capacity=10,
            results_summary='Secret results',
            is_published=False
        )
        
        # Check past events list (should not be there)
        url = reverse('past_events')
        response = self.client.get(url)
        self.assertNotContains(response, 'Unpublished Event')
        
        # Check event detail (summary should be hidden)
        url = reverse('event_detail', args=[past_event.id])
        response = self.client.get(url)
        self.assertNotContains(response, 'Secret results')
        self.assertContains(response, 'Results will be published here soon')
