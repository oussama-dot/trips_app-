from django.shortcuts import render
from django.views.generic import TemplateView
from django.http import HttpResponse
from .models import Trip , Note
# Create your views here.

class HomeView(TemplateView):
    template_name = 'trip/index.html'
    
def ListView(request):
    trips = Trip.objects.all()
    context = {
        "trips" : trips
        
    }
    return render(request, "trip/listing.html",context)
    