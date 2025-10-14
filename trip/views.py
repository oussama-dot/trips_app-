from django.shortcuts import render
from django.views.generic import TemplateView , CreateView , DetailView
from django.http import HttpResponse
from .models import Trip , Note
from django.urls import reverse_lazy
# Create your views here.

class HomeView(TemplateView):
    template_name = 'trip/index.html'
    
def ListView(request):
    trips = Trip.objects.filter(owner = request.user)
    context = {
        "trips" : trips
        
    }
    return render(request, "trip/listing.html",context)

class CreateTrip(CreateView):
    model = Trip
    success_url = reverse_lazy("list-view")
    fields =  ["country", "city" , "start_date" , "end_date"]
    def form_valid(self, form):
       form.instance.owner = self.request.user
       return super().form_valid(form)
class TripDetailView(DetailView):
    model = Trip
    def get_context_data(self, **kwargs):
       context =  super().get_context_data(**kwargs) 
       trip = context["object"]
       notes = trip.notes.all()
       context['notes'] = notes
       return context
       