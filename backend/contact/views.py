
from rest_framework.generics import CreateAPIView, ListAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from .models import (
    ContactSubmission,
    ContactFAQ,
    OfficeLocation,
    ContactOfficeCard,
    ContactPageSettings,
    DepartmentDirectory,
)
from .serializers import (
    ContactSubmissionSerializer,
    ContactFAQSerializer,
    OfficeLocationSerializer,
    ContactOfficeCardSerializer,
    DepartmentDirectorySerializer,
)


class ContactSubmissionAPIView(CreateAPIView):
    queryset = ContactSubmission.objects.all()
    serializer_class = ContactSubmissionSerializer
    permission_classes = [AllowAny]


class ContactFAQListAPIView(ListAPIView):
    queryset = ContactFAQ.objects.filter(is_active=True).order_by('order', 'id')
    serializer_class = ContactFAQSerializer
    permission_classes = [AllowAny]


class OfficeLocationListAPIView(ListAPIView):
    queryset = OfficeLocation.objects.filter(is_active=True).order_by('order', 'id')
    serializer_class = OfficeLocationSerializer
    permission_classes = [AllowAny]


class ContactOfficeCardListAPIView(ListAPIView):
    queryset = ContactOfficeCard.objects.filter(is_active=True).order_by('order', 'id')
    serializer_class = ContactOfficeCardSerializer
    permission_classes = [AllowAny]


class ContactDirectoryAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        settings_obj = ContactPageSettings.objects.first()
        if not settings_obj:
            settings_obj = ContactPageSettings.objects.create()
        departments = DepartmentDirectory.objects.filter(is_active=True).order_by('order', 'id')
        return Response({
            'directory_title': settings_obj.directory_title,
            'directory_subtitle': settings_obj.directory_subtitle,
            'response_badge': settings_obj.response_badge,
            'departments': DepartmentDirectorySerializer(departments, many=True).data,
        })

