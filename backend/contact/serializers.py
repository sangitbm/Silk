
from rest_framework import serializers
from .models import (
    ContactSubmission,
    ContactFAQ,
    OfficeLocation,
    ContactOfficeCard,
    ContactPageSettings,
    DepartmentDirectory,
)


class ContactSubmissionSerializer(serializers.ModelSerializer):

    class Meta:
        model = ContactSubmission

        fields = [
            'id',
            'reference_number',
            'first_name',
            'last_name',
            'email',
            'phone',
            'department',
            'subject',
            'message',
            'agreed_to_terms',
            'submitted_at',
        ]

        read_only_fields = [
            'id',
            'reference_number',
            'submitted_at',
        ]

    def validate_agreed_to_terms(self, value):
        if not value:
            raise serializers.ValidationError(
                "You must accept the privacy policy."
            )

        return value


class ContactFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactFAQ
        fields = ['id', 'question', 'answer', 'order']


class OfficeLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = OfficeLocation
        fields = [
            'id',
            'location_id',
            'name',
            'district',
            'coords',
            'elevation',
            'access',
            'visiting_notes',
            'order',
        ]


class ContactOfficeCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactOfficeCard
        fields = [
            'id',
            'office_type',
            'badge',
            'icon',
            'address',
            'phone',
            'email',
            'hours',
            'order',
        ]


class DepartmentDirectorySerializer(serializers.ModelSerializer):
    class Meta:
        model = DepartmentDirectory
        fields = ['id', 'name', 'purpose', 'email', 'order']


class ContactPageSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactPageSettings
        fields = ['directory_title', 'directory_subtitle', 'response_badge']

