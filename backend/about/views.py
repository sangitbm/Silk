from rest_framework.generics import RetrieveAPIView, ListAPIView

from .models import (
    AboutCompany,
    FoundingPrinciple,
    CompanyMilestone,
    BoardMember,
    LeadershipMember,
    GovernancePillar,
)

from .serializers import (
    AboutCompanySerializer,
    FoundingPrincipleSerializer,
    CompanyMilestoneSerializer,
    BoardMemberSerializer,
    LeadershipMemberSerializer,
    GovernancePillarSerializer,
)


class AboutCompanyAPIView(RetrieveAPIView):
    serializer_class = AboutCompanySerializer

    def get_object(self):
        company = AboutCompany.objects.first()
        if not company:
            company = AboutCompany.objects.create()
        return company


class FoundingPrincipleListAPIView(ListAPIView):
    serializer_class = FoundingPrincipleSerializer

    def get_queryset(self):
        return FoundingPrinciple.objects.filter(is_active=True).order_by("order")


class CompanyMilestoneListAPIView(ListAPIView):
    serializer_class = CompanyMilestoneSerializer

    def get_queryset(self):
        return CompanyMilestone.objects.filter(is_active=True).order_by("order")


class BoardMemberListAPIView(ListAPIView):
    serializer_class = BoardMemberSerializer

    def get_queryset(self):
        return BoardMember.objects.filter(is_active=True).order_by("order")


class LeadershipMemberListAPIView(ListAPIView):
    serializer_class = LeadershipMemberSerializer

    def get_queryset(self):
        return LeadershipMember.objects.filter(is_active=True).order_by("order")


class GovernancePillarListAPIView(ListAPIView):
    serializer_class = GovernancePillarSerializer

    def get_queryset(self):
        return GovernancePillar.objects.filter(is_active=True).order_by("order")
