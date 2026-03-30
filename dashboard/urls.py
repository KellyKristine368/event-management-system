from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('notifications/', views.notifications, name='notifications'),
    path('saved/', views.saved_events, name='saved_events'),
    path('review/<slug:slug>/', views.add_review, name='add_review'),
]