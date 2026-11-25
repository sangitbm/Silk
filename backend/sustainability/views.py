from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import (
    SustainabilityInitiative,
    SustainabilityGalleryItem,
    SustainabilityHero,
)

from .serializers import (
    SustainabilityInitiativeSerializer,
    SustainabilityGalleryItemSerializer,
    SustainabilityHeroSerializer,
)


class SustainabilityHeroAPIView(APIView):
    def get(self, request):
        hero = SustainabilityHero.objects.first()
        if not hero:
            hero = SustainabilityHero.objects.create()
        serializer = SustainabilityHeroSerializer(hero, context={"request": request})
        return Response(serializer.data)


class SustainabilityInitiativeListAPIView(generics.ListAPIView):
    serializer_class = SustainabilityInitiativeSerializer

    def get_queryset(self):
        return SustainabilityInitiative.objects.filter(is_active=True)


class SustainabilityGalleryListAPIView(generics.ListAPIView):
    serializer_class = SustainabilityGalleryItemSerializer

    def get_queryset(self):
        return SustainabilityGalleryItem.objects.filter(is_active=True)