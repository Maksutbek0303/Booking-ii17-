from rest_framework import serializers
from .models import (Country, UserProfile, City, Bonus, Hotel, HotelImage,
                     Room, Review, Booking)

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number', 'status')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class CountySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'user_image']


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name']


class BonusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bonus
        fields = ['bonus_name', 'bonus_image']

class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = ['hotel_image']


class HotelListSerializer(serializers.ModelSerializer):
    images = HotelImageSerializer(many=True, read_only=True)
    city = CitySerializer()

    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name', 'images', 'city', 'hotel_stars']


class CityDetailSerializer(serializers.ModelSerializer):
    c_hotel = HotelListSerializer(many=True, read_only=True)

    class Meta:
        model = City
        fields = ['city_name', 'c_hotel']


class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer()
    class Meta:
        model = Review
        fields = ['user', 'commit', 'stars', 'created_date']


class RoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['room_image', 'room_number', 'status', 'room_status', 'price']

class RoomDetailSerializer(serializers.ModelSerializer):
    bonus = BonusSerializer(many=True, read_only=True)

    class Meta:
        model = Room
        fields = ['room_image', 'room_number', 'status', 'room_status', 'price', 'description', 'bonus']


class HotelDetailSerializer(serializers.ModelSerializer):
    images = HotelImageSerializer(many=True, read_only=True)
    ratings = ReviewSerializer(many=True)
    city = CitySerializer()
    rooms = RoomListSerializer(many=True, read_only=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()


    class Meta:
        model = Hotel
        fields = ['city', 'id', 'hotel_name', 'hotel_stars', 'hotel_video', 'images', 'street', 'description',
                       'rooms', 'ratings', 'get_avg_rating', 'get_count_people']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'
