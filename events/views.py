from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.utils import timezone
from .models import Event, Registration

def event_list(request):
    events = Event.objects.filter(date__gte=timezone.now().date()).order_by('date', 'time')
    return render(request, 'events/event_list.html', {'events': events})

def past_events(request):
    events = Event.objects.filter(date__lt=timezone.now().date(), is_published=True).order_by('-date', '-time')
    return render(request, 'events/past_events.html', {'events': events})

def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    is_registered = False
    if request.user.is_authenticated:
        is_registered = Registration.objects.filter(user=request.user, event=event).exists()
    
    context = {
        'event': event,
        'is_registered': is_registered,
        'is_full': event.is_full(),
        'today': timezone.now().date()
    }
    
    if not is_registered and not event.is_full() and request.user.is_authenticated:
        from .forms import EventRegistrationForm
        context['form'] = EventRegistrationForm()
        
    return render(request, 'events/event_detail.html', context)

@login_required
def register_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if event.date < timezone.now().date():
        messages.error(request, 'This event has already ended.')
        return redirect('event_detail', event_id=event.id)
    if event.is_full():
        messages.error(request, 'This event is already full.')
        return redirect('event_detail', event_id=event.id)
    
    from .forms import EventRegistrationForm
    if request.method == 'POST':
        form = EventRegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save(commit=False)
            registration.user = request.user
            registration.event = event
            registration.save()
            messages.success(request, f'Successfully registered for {event.title}!')
            return redirect('event_detail', event_id=event.id)
        else:
            messages.error(request, 'Please correct the errors in the form.')
    else:
        form = EventRegistrationForm()
        
    return render(request, 'events/event_detail.html', {
        'event': event, 
        'form': form, 
        'is_full': False, 
        'is_registered': False,
        'today': timezone.now().date()
    })

@login_required
def unregister_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    registration = Registration.objects.filter(user=request.user, event=event).first()
    
    if registration:
        registration.delete()
        messages.success(request, f'You have successfully unregistered from {event.title}.')
    else:
        messages.error(request, 'You were not registered for this event.')
        
    return redirect('event_detail', event_id=event.id)

@login_required
def my_schedule(request):
    registrations = Registration.objects.filter(user=request.user, event__date__gte=timezone.now().date()).order_by('event__date', 'event__time')
    return render(request, 'events/my_schedule.html', {'registrations': registrations})

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('event_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})
