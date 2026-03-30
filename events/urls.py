from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_list, name='event_list'),
    path('create/', views.create_event, name='create_event'),
    path('<slug:slug>/', views.event_detail, name='event_detail'),
    path('<slug:slug>/edit/', views.edit_event, name='edit_event'),
    path('<slug:slug>/delete/', views.delete_event, name='delete_event'),
    path('<slug:slug>/save/', views.save_event, name='save_event'),
] 