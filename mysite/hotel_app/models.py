from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField

class Country(models.Model):
    country_name = models.CharField(max_length=100)
    country_image = models.ImageField(upload_to='images/', null=True, blank=True)

    def __str__(self):
        return self.country_name

class UserProfile(AbstractUser):
    user_image = models.ImageField(upload_to='user_images')
    STATUS_CHOICES = (
        ('client', 'client'),
        ('owner', 'owner')
    )
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18), MaxValueValidator(70)], null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    status = models.CharField(choices=STATUS_CHOICES, default='client', max_length=10)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f'{self.first_name}'


class City(models.Model):
    country_name = models.ForeignKey(Country, on_delete=models.CASCADE)
    city_name = models.CharField(max_length=52)
    city_image = models.ImageField(upload_to='City_images/', null=True, blank=True)

    def __str__(self):
        return f'{self.city_name}'

class Bonus(models.Model):
    bonus_name = models.CharField(max_length=100)
    bonus_image = models.ImageField(upload_to='bonus_images/', null=True, blank=True)

    def __str__(self):
        return self.bonus_name


class Hotel(models.Model):
    hotel_name = models.CharField(max_length=100)
    street = models.CharField(max_length=100)
    postal_index = models.PositiveIntegerField()
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='c_hotel')
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    description = models.TextField()
    hotel_video = models.FileField(upload_to='hotel_videos/', null=True, blank=True)
    hotel_stars = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])

    def get_avg_rating(self):
        score = self.ratings.all()
        if score.exists():
            return round(sum([i.stars for i in score]) / score.count(), 2)
        return 0

    def get_count_people(self):
        return self.ratings.count()


    def __str__(self):
        return f'{self.hotel_name}, {self.city}'


class HotelImage(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='images')
    hotel_image = models.ImageField(upload_to='hotel_images/', null=True, blank=True)

    def __str__(self):
        return f'{self.hotel}'


class Room(models.Model):
    TYPE_CHOICES = (
        ('SIMPLE', 'SIMPLE'),
        ('LUX', 'LUX'),
        ('VIP', 'VIP'),
        ('PRESIDENT', 'PRESIDENT')
    )
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms')
    STATUS_CHOICES = (
        ('свободен', 'свободен'),
        ('забронирован', 'забронирован'),
        ('занят', 'занят')
    )
    room_status = models.CharField(choices=STATUS_CHOICES)
    room_name = models.CharField(max_length=100)
    room_image = models.ImageField(upload_to='room_images/', null=True, blank=True)
    room_number = models.IntegerField()
    status = models.CharField(choices=TYPE_CHOICES, default='SIMPLE', max_length=10)
    room_for_person = models.PositiveIntegerField()
    bonus = models.ManyToManyField(Bonus)
    price = models.PositiveIntegerField()
    description = models.TextField()


    def __str__(self):
        return f'{self.room_name}, {self.status}'


class Review(models.Model):
    stars = models.PositiveSmallIntegerField(choices=[(i,str(i))for i in range(1,6)])
    commit = models.TextField()
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='ratings')
    created_date = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'{self.user}, {self.hotel}'


class Booking(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    total_price = models.PositiveIntegerField(default=0)
    STATUS_BOOK_CHOICES = (
        ('отменено', 'отменено'),
        ('подтверждено', 'подтверждено')
    )
    status_book = models.CharField(max_length=16, choices=STATUS_BOOK_CHOICES)

    def __str__(self):
        return f'{self.user}, {self.hotel}, {self.room}, {self.status_book}'


