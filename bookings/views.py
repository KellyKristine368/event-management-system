from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Booking, Ticket, Payment
from events.models import Event, TicketType
import uuid


@login_required
def book_event(request, slug):
    event = get_object_or_404(Event, slug=slug, status='published')
    ticket_types = event.ticket_types.all()

    if event.is_sold_out():
        messages.error(request, 'Sorry this event is sold out!')
        return redirect('event_detail', slug=slug)

    if request.method == 'POST':
        ticket_type_id = request.POST['ticket_type']
        quantity = int(request.POST.get('quantity', 1))
        ticket_type = get_object_or_404(TicketType, id=ticket_type_id)

        if quantity > ticket_type.tickets_remaining():
            messages.error(request, 'Not enough tickets available')
            return redirect('book_event', slug=slug)

        total_price = ticket_type.price * quantity

        booking = Booking.objects.create(
            user=request.user,
            event=event,
            ticket_type=ticket_type,
            quantity=quantity,
            total_price=total_price,
            status='confirmed' if ticket_type.is_free else 'pending'
        )

        # Create individual tickets
        for _ in range(quantity):
            Ticket.objects.create(booking=booking)

        if ticket_type.is_free:
            messages.success(request, 'Booking confirmed successfully!')
            return redirect('booking_detail', booking_id=booking.booking_id)
        else:
            return redirect('checkout', booking_id=booking.booking_id)

    return render(request, 'bookings/book_event.html', {
        'event': event,
        'ticket_types': ticket_types,
    })


@login_required
def booking_detail(request, booking_id):
    booking = get_object_or_404(
        Booking,
        booking_id=booking_id,
        user=request.user
    )
    return render(request, 'bookings/booking_detail.html', {'booking': booking})


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(
        user=request.user
    ).order_by('-booked_at')
    return render(request, 'bookings/my_bookings.html', {'bookings': bookings})


@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(
        Booking,
        booking_id=booking_id,
        user=request.user
    )
    if booking.status == 'confirmed':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully!')
    else:
        messages.error(request, 'This booking cannot be cancelled')
    return redirect('my_bookings')


@login_required
def checkout(request, booking_id):
    booking = get_object_or_404(
        Booking,
        booking_id=booking_id,
        user=request.user
    )

    if request.method == 'POST':
        # Payment logic goes here (Stripe etc)
        Payment.objects.create(
            booking=booking,
            transaction_id=str(uuid.uuid4()),
            amount=booking.total_price,
            status='successful',
            payment_method='card',
            paid_at=timezone.now()
        )
        booking.status = 'confirmed'
        booking.save()
        messages.success(request, 'Payment successful! Booking confirmed!')
        return redirect('booking_detail', booking_id=booking.booking_id)

    return render(request, 'bookings/checkout.html', {'booking': booking})