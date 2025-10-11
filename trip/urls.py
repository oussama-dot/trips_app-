from django.urls import path
from .views import ListView , CreateTrip
urlpatterns = [
    path('dashboard/',ListView , name = "list-view"),
    path('dashboard/trip/create/',CreateTrip.as_view(), name= "trip-create")
]


