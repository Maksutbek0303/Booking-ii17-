from django.urls import path, include
from rest_framework import routers
from .views import (CountryViewSet, UserProfileViewSet, CityListViewSet, CustomLoginView,
                    CityDetailViewSet, RoomDetailViewSet, LogoutView, RegisterView,
                    BonusViewSet, HotelListViewSet, HotelDetailViewSet, HotelImageViewSet,
                    RoomListViewSet, ReviewViewSet, BookingViewSet)

router = routers.DefaultRouter()
router.register('country', CountryViewSet)
router.register('user', UserProfileViewSet)
router.register('bonus', BonusViewSet)
router.register('hotel_image', HotelImageViewSet)
router.register('review', ReviewViewSet)
router.register('booking', BookingViewSet)



urlpatterns = [
    path('',include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('city/', CityListViewSet.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailViewSet.as_view(), name='city_detail'),
    path('hotel/', HotelListViewSet.as_view(), name='hotel_list'),
    path('hotel/<int:pk>/', HotelDetailViewSet.as_view(), name='hotel_detail'),
    path('room/', RoomListViewSet.as_view(), name='room_list'),
    path('room/<int:pk>/', RoomDetailViewSet.as_view(), name='room_detail')
]