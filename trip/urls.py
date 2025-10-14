from django.urls import path
from .views import ListView , CreateTrip , TripDetailView
urlpatterns = [
    path('dashboard/',ListView , name = "list-view"),
    path('dashboard/trip/create/',CreateTrip.as_view(), name= "trip-create"),
    path('dashboard/trip/<int:pk>/',TripDetailView.as_view(), name= "trip-detail")
]


