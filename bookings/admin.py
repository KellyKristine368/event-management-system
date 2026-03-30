from django.contrib import admin
from .models import Booking, Ticket, Payment


class TicketInline(admin.TabularInline):
    model = Ticket
    extra = 0
    readonly_fields = ('ticket_code',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('booking_id', 'user', 'event', 'ticket_type', 'quantity', 'total_price', 'status', 'booked_at')
    list_filter = ('status',)
    search_fields = ('user__username', 'event__title', 'booking_id')
    readonly_fields = ('booking_id',)
    inlines = [TicketInline]


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('ticket_code', 'booking', 'is_used', 'used_at')
    list_filter = ('is_used',)
    search_fields = ('ticket_code',)
    readonly_fields = ('ticket_code',)


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'booking', 'amount', 'status', 'payment_method', 'paid_at')
    list_filter = ('status', 'payment_method')
    search_fields = ('transaction_id', 'booking__user__username')
    readonly_fields = ('transaction_id',)