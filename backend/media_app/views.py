
from rest_framework.generics import ListAPIView, RetrieveAPIView

from .models import (
    MediaArticle,
    GalleryImage,
    MediaVideo,
    MediaKitAsset,
)

from .serializers import (
    MediaArticleSerializer,
    GalleryImageSerializer,
    MediaVideoSerializer,
    MediaKitAssetSerializer,
)


class MediaArticleListAPIView(ListAPIView):
    queryset = MediaArticle.objects.all()
    serializer_class = MediaArticleSerializer


class MediaArticleDetailAPIView(RetrieveAPIView):
    queryset = MediaArticle.objects.all()
    serializer_class = MediaArticleSerializer
    lookup_field = "slug"


class GalleryImageListAPIView(ListAPIView):
    queryset = GalleryImage.objects.all()
    serializer_class = GalleryImageSerializer


class MediaVideoListAPIView(ListAPIView):
    queryset = MediaVideo.objects.all()
    serializer_class = MediaVideoSerializer


class MediaKitAssetListAPIView(ListAPIView):
    queryset = MediaKitAsset.objects.filter(is_active=True).order_by("order", "id")
    serializer_class = MediaKitAssetSerializer

