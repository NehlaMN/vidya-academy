from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('events/', views.event_list, name='event_list'),
    path('past-events/', views.past_events, name='past_events'),
    path('event/<int:event_id>/', views.event_detail, name='event_detail'),
    path('event/<int:event_id>/register/', views.register_event, name='register_event'),
    path('event/<int:event_id>/unregister/', views.unregister_event, name='unregister_event'),
    path('my-schedule/', views.my_schedule, name='my_schedule'),
    
    # Authentication
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/', views.signup, name='signup'),
]
