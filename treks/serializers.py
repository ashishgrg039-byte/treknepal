
from rest_framework import serializers
from .models import Trek, Review


class TrekSerializer(serializers.ModelSerializer):
    average_rating = serializers.ReadOnlyField()
    review_count = serializers.ReadOnlyField()

    class Meta:
        model = Trek
        fields = [
            'id',
            'name',
            'slug',
            'region',
            'difficulty',
            'duration_days',
            'max_altitude_m',
            'best_season',
            'description',
            'cover_image',
            'created_at',
            'average_rating',
            'review_count',
        ]



class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    trek = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = [
            'id',
            'trek',
            'user',
            'rating',
            'comment',
            'created_at',
        ]
        read_only_fields = ['trek', 'user', 'created_at']

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "Rating must be between 1 and 5."
            )
        return value
