from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Project, ProjectHero
from .serializers import ProjectSerializer, ProjectHeroSerializer


class ProjectHeroAPIView(APIView):
    def get(self, request):
        hero = ProjectHero.objects.first()
        if not hero:
            hero = ProjectHero.objects.create()
        serializer = ProjectHeroSerializer(hero, context={'request': request})
        return Response(serializer.data)


class ProjectListAPIView(ListAPIView):
    serializer_class = ProjectSerializer

    def get_queryset(self):
        return Project.objects.filter(
            is_active=True
        ).prefetch_related(
            'specifications',
            'gallery',
            'flow_steps'
        )


class ProjectDetailAPIView(RetrieveAPIView):
    serializer_class = ProjectSerializer
    lookup_field = 'slug'

    def get_queryset(self):
        return Project.objects.filter(
            is_active=True
        ).prefetch_related(
            'specifications',
            'gallery',
            'flow_steps'
        )