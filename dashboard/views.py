from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Notification, Review, SavedEvent
from events.models import Event
from bookings.models import Booking


@login_required
def dashboard(request):
    user = request.user

    if user.is_organizer():
        events = Event.objects.filter(organizer=user).order_by('-created_at')
        total_events = events.count()
        total_bookings = Booking.objects.filter(event__organizer=user).count()
        recent_bookings = Booking.objects.filter(
            event__organizer=user
        ).order_by('-booked_at')[:5]

        return render(request, 'dashboard/organizer_dashboard.html', {
            'events': events,
            'total_events': total_events,
            'total_bookings': total_bookings,
            'recent_bookings': recent_bookings,
        })
    else:
        my_bookings = Booking.objects.filter(
            user=user
        ).order_by('-booked_at')[:5]
        saved_events = SavedEvent.objects.filter(user=user)
        notifications = Notification.objects.filter(
            user=user,
            is_read=False
        )[:5]

        return render(request, 'dashboard/attendee_dashboard.html', {
            'my_bookings': my_bookings,
            'saved_events': saved_events,
            'notifications': notifications,
        })


@login_required
def notifications(request):
    notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')
    notifications.filter(is_read=False).update(is_read=True)
    return render(request, 'dashboard/notifications.html', {
        'notifications': notifications
    })


@login_required
def add_review(request, slug):
    event = get_object_or_404(Event, slug=slug)

    has_booking = Booking.objects.filter(
        user=request.user,
        event=event,
        status='confirmed'
    ).exists()

    if not has_booking:
        messages.error(request, 'You can only review events you have attended')
        return redirect('event_detail', slug=slug)

    if request.method == 'POST':
        rating = request.POST['rating']
        comment = request.POST.get('comment', '')

        Review.objects.update_or_create(
            user=request.user,
            event=event,
            defaults={'rating': rating, 'comment': comment}
        )
        messages.success(request, 'Review submitted successfully!')
        return redirect('event_detail', slug=slug)

    return render(request, 'dashboard/add_review.html', {'event': event})


@login_required
def saved_events(request):
    saved = SavedEvent.objects.filter(user=request.user).order_by('-saved_at')
    return render(request, 'dashboard/saved_events.html', {'saved_events': saved})