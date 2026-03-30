from django.contrib import admin
from .models import Category, Event, TicketType, EventImage

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


class TicketTypeInline(admin.TabularInline):
    model = TicketType
    extra = 1


class EventImageInline(admin.TabularInline):
    model = EventImage
    extra = 1


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'organizer', 'category', 'status', 'event_type', 'start_date', 'is_featured')
    list_filter = ('status', 'event_type', 'category', 'is_featured')
    search_fields = ('title', 'organizer__username', 'city', 'country')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [TicketTypeInline, EventImageInline]
    list_editable = ('is_featured', 'status')


@admin.register(TicketType)
class TicketTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'event', 'price', 'quantity', 'is_free')
    list_filter = ('is_free',)
    search_fields = ('name', 'event__title')