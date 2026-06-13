from django.urls import path
from .views import (
    SendOTP,
    VerifyOTP,
    UserProfileView,
    UserAddressView,
    AdminLogin,
    AdminCustomerListView,
    ContactSupportView,
    WishlistView,
    
)

urlpatterns = [
    path("send-otp/", SendOTP.as_view()),
    path("verify-otp/", VerifyOTP.as_view()),
    path("profile/", UserProfileView.as_view()),
    path("admin-login/", AdminLogin.as_view()),
    path("addresses/", UserAddressView.as_view()),
    path("addresses/<int:pk>/", UserAddressView.as_view()),
    path("admin-customers/", AdminCustomerListView.as_view()),
    path("contact/", ContactSupportView.as_view()),
    path("wishlist/", WishlistView.as_view()),
    
]
