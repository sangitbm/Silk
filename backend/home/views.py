from rest_framework.generics import RetrieveAPIView, ListAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .models import SiteSettings, HeroSlide, PageHeroHeader
from .serializers import (
    SiteSettingsSerializer,
    HeroSlideSerializer,
    PageHeroHeaderSerializer,
)


class SiteSettingsAPIView(RetrieveAPIView):
    serializer_class = SiteSettingsSerializer

    def get_object(self):
        settings = SiteSettings.objects.first()
        if not settings:
            settings = SiteSettings.objects.create()
        return settings


class HeroSlideListAPIView(ListAPIView):
    serializer_class = HeroSlideSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs = HeroSlide.objects.filter(is_active=True).order_by('order', 'id')
        page = self.request.query_params.get('page')
        if page:
            qs = qs.filter(page=page)
        return qs


class PageHeroHeaderAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        page = request.query_params.get('page', 'home')
        header = PageHeroHeader.objects.filter(page=page).first()
        if not header:
            return Response({
                'page': page,
                'title': '',
                'subtitle': '',
                'tagline_left': '',
                'tagline_right': '',
                'side_tagline': '',
                'extra_note': '',
            })
        serializer = PageHeroHeaderSerializer(header)
        return Response(serializer.data)

