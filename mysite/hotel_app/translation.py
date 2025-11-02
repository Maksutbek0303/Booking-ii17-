from .models import Country, City, Bonus, Hotel, Room
from modeltranslation.translator import TranslationOptions,register

@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name',)


@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)


@register(Bonus)
class BonusTranslationOptions(TranslationOptions):
    fields = ('bonus_name',)


@register(Hotel)
class HotelTranslationOptions(TranslationOptions):
    fields = ('hotel_name', 'description')


@register(Room)
class RoomTranslationOptions(TranslationOptions):
    fields = ('room_name', 'description')
