from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404
from rest_framework import viewsets
from rest_framework.parsers import MultiPartParser, FormParser

from .models import Destination, DestinationImage
from .serializers import DestinationSerializer, DestinationImageSerializer


# API viewsets (CRUD via REST)

class DestinationViewSet(viewsets.ModelViewSet):
    queryset = Destination.objects.all().order_by('-created_at')
    serializer_class = DestinationSerializer


class DestinationImageViewSet(viewsets.ModelViewSet):
    queryset = DestinationImage.objects.all()
    serializer_class = DestinationImageSerializer
    parser_classes = [MultiPartParser, FormParser]



# Regular Django views for HTML pages

def destination_list(request):
    destinations = Destination.objects.all().order_by('-created_at')
    return render(request, "tourist_app/list.html", {"destinations": destinations})


def destination_detail(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    return render(request, "tourist_app/detail.html", {"destination": destination})

# tourist_app/views.py

from django.shortcuts import render

def destination_spa(request):
    return render(request, "tourist_app/spa.html")
