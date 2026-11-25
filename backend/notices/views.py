from rest_framework import status
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Notice, NoticeSubscriber, NoticePageSettings, NoticeCategory
from .serializers import (
    NoticeSerializer,
    NoticeSubscriberSerializer,
    NoticePageSettingsSerializer,
    NoticeCategorySerializer,
)


class NoticeCategoryListAPIView(ListAPIView):
    queryset = NoticeCategory.objects.all().order_by("name")
    serializer_class = NoticeCategorySerializer
    permission_classes = [AllowAny]


class NoticeListAPIView(ListAPIView):
    queryset = (
        Notice.objects.select_related("category")
        .prefetch_related("agendas")
        .order_by("-published_date", "-id")
    )
    serializer_class = NoticeSerializer
    permission_classes = [AllowAny]


class NoticeDetailAPIView(RetrieveAPIView):
    queryset = Notice.objects.select_related("category").prefetch_related("agendas").all()
    serializer_class = NoticeSerializer
    permission_classes = [AllowAny]
    lookup_field = "slug"


class NoticePageSettingsAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        settings_obj = NoticePageSettings.objects.first()
        if not settings_obj:
            settings_obj = NoticePageSettings.objects.create()
        return Response(NoticePageSettingsSerializer(settings_obj).data)


class NoticeSubscribeAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = (request.data.get("email") or "").strip().lower()
        if not email:
            return Response(
                {"error": "Please enter a valid email address."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        existing = NoticeSubscriber.objects.filter(email__iexact=email).first()
        if existing:
            if not existing.is_active:
                existing.is_active = True
                existing.save(update_fields=["is_active"])
                return Response(
                    {
                        "message": "Your subscription has been reactivated for Silk Power Limited statutory notice alerts.",
                        "email": existing.email,
                    },
                    status=status.HTTP_200_OK,
                )
            return Response(
                {
                    "message": "This email is already registered for Silk Power Limited statutory notice alerts.",
                    "email": existing.email,
                },
                status=status.HTTP_200_OK,
            )

        serializer = NoticeSubscriberSerializer(data={"email": email})
        serializer.is_valid(raise_exception=True)
        subscriber = serializer.save()
        return Response(
            {
                "message": "Thank you! Your email has been registered for Silk Power Limited statutory notice alerts.",
                "email": subscriber.email,
            },
            status=status.HTTP_201_CREATED,
        )
