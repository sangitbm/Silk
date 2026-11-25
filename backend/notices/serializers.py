from rest_framework import serializers

from .models import Notice, NoticeAgenda, NoticeSubscriber, NoticePageSettings, NoticeCategory


class NoticeCategorySerializer(serializers.ModelSerializer):
    notices_count = serializers.IntegerField(source='notices.count', read_only=True)

    class Meta:
        model = NoticeCategory
        fields = ['id', 'name', 'notices_count']


class NoticeAgendaSerializer(serializers.ModelSerializer):
    class Meta:
        model = NoticeAgenda
        fields = ['id', 'text', 'order']


class NoticeSerializer(serializers.ModelSerializer):
    agendas = NoticeAgendaSerializer(many=True, read_only=True)
    category = serializers.CharField(source='category.name', default='', read_only=True)
    category_id = serializers.IntegerField(source='category.id', default=None, read_only=True)

    document_url = serializers.SerializerMethodField()
    file_size = serializers.SerializerMethodField()

    class Meta:
        model = Notice
        fields = [
            'id',
            'slug',
            'title',
            'category',
            'category_id',
            'published_date',
            'reference_number',
            'status',
            'urgent',
            'summary',
            'meeting_time',
            'venue',
            'signatory',
            'officer',
            'book_closure_note',
            'document_url',
            'file_size',
            'agendas',
        ]

    def get_document_url(self, obj):
        if not obj.document:
            return None

        request = self.context.get('request')

        if request:
            return request.build_absolute_uri(obj.document.url)

        return obj.document.url

    def get_file_size(self, obj):
        if not obj.document:
            return None

        try:
            size = obj.document.size

            if size < 1024 * 1024:
                return f"{size / 1024:.0f} KB"

            return f"{size / (1024 * 1024):.1f} MB"

        except (FileNotFoundError, OSError):
            return None


class NoticeSubscriberSerializer(serializers.ModelSerializer):
    class Meta:
        model = NoticeSubscriber
        fields = ['id', 'email', 'is_active', 'subscribed_at']
        read_only_fields = ['id', 'is_active', 'subscribed_at']


class NoticePageSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = NoticePageSettings
        fields = [
            'alert_eyebrow',
            'alert_title',
            'alert_description',
            'alert_privacy_note',
            'desk_title',
            'desk_subtitle',
            'desk_description',
            'desk_email',
            'desk_hotline',
            'desk_location',
            'letterhead_company',
            'letterhead_address',
            'letterhead_registration',
            'letterhead_email',
            'letterhead_phone',
            'stamp_title',
            'stamp_location',
        ]
