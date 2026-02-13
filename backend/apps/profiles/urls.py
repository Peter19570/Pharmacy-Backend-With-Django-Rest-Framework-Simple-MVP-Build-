from django.urls import path
from .views import ProfileView, UpdateProfileView

urlpatterns = [
    path("me/", ProfileView.as_view()),
    path("me/<uuid:id>/", UpdateProfileView.as_view()),
]
