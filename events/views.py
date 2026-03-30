from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.text import slugify
from django.db.models import Q
from .models import Event, Category, TicketType
from dashboard.models import SavedEvent


def event_list(request):
    events = Event.objects.filter(status='published').order_by('-created_at')
    categories = Category.objects.all()

    # Search
    query = request.GET.get('q')
    if query:
        events = events.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(city__icontains=query)
        )

    # Filter by category
    category_slug = request.GET.get('category')
    if category_slug:
        events = events.filter(category__slug=category_slug)

    # Filter by event type
    event_type = request.GET.get('type')
    if event_type:
        events = events.filter(event_type=event_type)

    featured_events = Event.objects.filter(status='published', is_featured=True)[:4]

    return render(request, 'events/events_list.html', {
        'events': events,
        'categories': categories,
        'featured_events': featured_events,
        'query': query,
    })


def event_detail(request, slug):
    event = get_object_or_404(Event, slug=slug, status='published')
    ticket_types = event.ticket_types.all()
    reviews = event.reviews.all().order_by('-created_at')
    images = event.images.all()
    is_saved = False

    if request.user.is_authenticated:
        is_saved = SavedEvent.objects.filter(
            user=request.user,
            event=event
        ).exists()

    return render(request, 'events/event_detail.html', {
        'event': event,
        'ticket_types': ticket_types,
        'reviews': reviews,
        'images': images,
        'is_saved': is_saved,
    })


@login_required
def create_event(request):
    if not request.user.is_organizer():
        messages.error(request, 'Only organizers can create events')
        return redirect('event_list')

    if request.method == 'POST':
        event = Event.objects.create(
            organizer=request.user,
            title=request.POST['title'],
            slug=slugify(request.POST['title']),
            description=request.POST['description'],
            category_id=request.POST['category'],
            event_type=request.POST['event_type'],
            venue=request.POST.get('venue', ''),
            address=request.POST.get('address', ''),
            city=request.POST.get('city', ''),
            country=request.POST.get('country', ''),
            virtual_link=request.POST.get('virtual_link', ''),
            start_date=request.POST['start_date'],
            end_date=request.POST['end_date'],
            registration_deadline=request.POST['registration_deadline'],
            total_capacity=request.POST['total_capacity'],
            thumbnail=request.FILES['thumbnail'],
            status='draft'
        )
        messages.success(request, 'Event created successfully!')
        return redirect('event_detail', slug=event.slug)

    categories = Category.objects.all()
    return render(request, 'events/create_event.html', {'categories': categories})


@login_required
def edit_event(request, slug):
    event = get_object_or_404(Event, slug=slug, organizer=request.user)

    if request.method == 'POST':
        event.title = request.POST['title']
        event.description = request.POST['description']
        event.category_id = request.POST['category']
        event.event_type = request.POST['event_type']
        event.venue = request.POST.get('venue', '')
        event.address = request.POST.get('address', '')
        event.city = request.POST.get('city', '')
        event.country = request.POST.get('country', '')
        event.start_date = request.POST['start_date']
        event.end_date = request.POST['end_date']
        event.total_capacity = request.POST['total_capacity']
        event.status = request.POST.get('status', 'draft')
        if 'thumbnail' in request.FILES:
            event.thumbnail = request.FILES['thumbnail']
        event.save()
        messages.success(request, 'Event updated successfully!')
        return redirect('event_detail', slug=event.slug)

    categories = Category.objects.all()
    return render(request, 'events/edit_event.html', {
        'event': event,
        'categories': categories
    })


@login_required
def delete_event(request, slug):
    event = get_object_or_404(Event, slug=slug, organizer=request.user)
    if request.method == 'POST':
        event.delete()
        messages.success(request, 'Event deleted successfully!')
        return redirect('dashboard')
    return render(request, 'events/delete_event.html', {'event': event})


@login_required
def save_event(request, slug):
    event = get_object_or_404(Event, slug=slug)
    saved, created = SavedEvent.objects.get_or_create(
        user=request.user,
        event=event
    )
    if not created:
        saved.delete()
        messages.info(request, 'Event removed from saved list')
    else:
        messages.success(request, 'Event saved successfully!')
    return redirect('event_detail', slug=slug)