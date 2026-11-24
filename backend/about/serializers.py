from rest_framework import serializers

from .models import (
    AboutCompany,
    FoundingPrinciple,
    CompanyMilestone,
    BoardMember,
    LeadershipMember,
    GovernancePillar,
)


class AboutCompanySerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    hero_background_image = serializers.SerializerMethodField()

    class Meta:
        model = AboutCompany
        fields = [
            "id",
            "title",
            "paragraph_one",
            "paragraph_two",
            "paragraph_three",
            "commitment_label",
            "commitment_line_one",
            "commitment_line_two",
            "commitment_line_three",
            "vision_title",
            "vision_text",
            "mission_title",
            "mission_text",
            "ownership_promoter_percent",
            "ownership_public_percent",
            "ownership_description",
            "image",
            "hero_background_image",
            "hero_tagline_left",
            "hero_tagline_right",
            "hero_subtitle",
            "hero_project_name",
            "hero_project_label",
            "hero_project_location",
        ]

    def get_image(self, obj):
        if obj.image:
            request = self.context.get("request")
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return obj.image_url or None

    def get_hero_background_image(self, obj):
        if obj.hero_background_image:
            request = self.context.get("request")
            if request:
                return request.build_absolute_uri(obj.hero_background_image.url)
            return obj.hero_background_image.url
        return None


class FoundingPrincipleSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoundingPrinciple
        fields = [
            "id",
            "title",
            "description",
            "icon",
            "order",
        ]


class CompanyMilestoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanyMilestone
        fields = [
            "id",
            "year",
            "month",
            "date",
            "title",
            "order",
        ]


class BoardMemberSerializer(serializers.ModelSerializer):
    photo = serializers.SerializerMethodField()

    class Meta:
        model = BoardMember
        fields = [
            "id",
            "name",
            "role",
            "photo",
            "order",
        ]

    def get_photo(self, obj):
        if not obj.photo:
            return None

        request = self.context.get("request")
        if request:
            return request.build_absolute_uri(obj.photo.url)
        return obj.photo.url


class LeadershipMemberSerializer(serializers.ModelSerializer):
    desc = serializers.CharField(source="description", read_only=True)

    class Meta:
        model = LeadershipMember
        fields = [
            "id",
            "title",
            "description",
            "desc",
            "order",
        ]


class GovernancePillarSerializer(serializers.ModelSerializer):
    desc = serializers.CharField(source="description", read_only=True)

    class Meta:
        model = GovernancePillar
        fields = [
            "id",
            "title",
            "description",
            "desc",
            "order",
        ]
