from rest_framework import serializers
from .models import News, NewsImage


class NewsImageSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return obj.image.url if obj.image else None

    class Meta:
        model  = NewsImage
        fields = ['id', 'image', 'order']


class NewsSerializer(serializers.ModelSerializer):
    """Ro'yxat uchun — images yo'q (tezroq)."""
    class Meta:
        model  = News
        fields = ['id', 'title', 'short_content', 'image', 'created_at']


class NewsDetailSerializer(serializers.ModelSerializer):
    """Bitta yangilik uchun — images bilan."""
    images = NewsImageSerializer(many=True, read_only=True)

    class Meta:
        model  = News
        fields = ['id', 'title', 'short_content', 'content', 'image', 'images', 'created_at']