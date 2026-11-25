from rest_framework import serializers
from .models import SiteSettings, HeroSlide, PageHeroHeader


class SiteSettingsSerializer(serializers.ModelSerializer):
    logo_url = serializers.SerializerMethodField()

    class Meta:
        model = SiteSettings
        fields = [
            'company_name',
            'logo_url',
            'registered_office',
            'project_site',
            'contact_number',
            'contact_email',
            'footer_tagline',
            'copyright_text',
            'linkedin_url',
            'facebook_url',
            'youtube_url',
            'x_twitter_url',
            'show_navbar_cta',
            'navbar_cta_text',
            'navbar_cta_url',
            'show_navbar_search',
        ]

    def get_logo_url(self, obj):
        if not obj.logo:
            return None

        request = self.context.get('request')

        if request:
            return request.build_absolute_uri(obj.logo.url)

        return obj.logo.url


class HeroSlideSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    resolved_image = serializers.SerializerMethodField()

    class Meta:
        model = HeroSlide
        fields = [
            'id',
            'page',
            'title',
            'subtitle',
            'image_url',
            'resolved_image',
            'order',
            'is_active',
        ]

    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return obj.image_url or ''

    def get_resolved_image(self, obj):
        return self.get_image_url(obj)


class PageHeroHeaderSerializer(serializers.ModelSerializer):
    class Meta:
        model = PageHeroHeader
        fields = [
            'id',
            'page',
            'title',
            'subtitle',
            'tagline_left',
            'tagline_right',
            'side_tagline',
            'extra_note',
        ]

