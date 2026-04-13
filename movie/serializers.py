from rest_framework import serializers

from .models import Studio,Genre,Movie,MovieImage



class MovieImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieImage
        fields = ['id', 'image', 'movie']

class StudioSerializer(serializers.ModelSerializer):
    movies=serializers.StringRelatedField(many=True,read_only=True)
    # StringRelatedField tek studionu deyilde api-da butun ozelliklerini getirmesi ucun istifade olunur 
    class Meta:
        model = Studio
        fields = ['id', 'title', 'location', 'movies']


class GenreSerializer(serializers.ModelSerializer):
    movies=serializers.StringRelatedField(many=True,read_only=True)
    class Meta:
        model = Genre
        fields = ['id', 'title', 'for_kids', 'movies']





class MovieSerializer(serializers.ModelSerializer):
    studio = StudioSerializer(read_only=True)
    genres = GenreSerializer(many=True, read_only=True)

    studio_id = serializers.IntegerField(write_only=True)
    genres_ids = serializers.ListField(write_only=True)

    movie_images = MovieImageSerializer(
        many=True,
        read_only=True,
        source='movieimage_set'
    )

    class Meta:
        model = Movie
        fields = [
            'id',
            'title',
            'imdb',
            'duration',
            'local',
            'release',
            'updated',
            'created',
            'user',
            'studio',
            'genres',
            'studio_id',
            'genres_ids',
            'movie_images',
        ]

    def create(self, validated_data):
        genres = validated_data.pop('genres_ids', [])
        studio_id = validated_data.pop('studio_id')

        movie = Movie.objects.create(studio_id=studio_id, **validated_data)

        movie.genres.set(genres)

        return movie

