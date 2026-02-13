from django.urls import path
from .views import SaleListView, SaleDetailView

urlpatterns = [
    path("all/", SaleListView.as_view()),
    path("details/<str:transaction_code>/", SaleDetailView.as_view()),
]
