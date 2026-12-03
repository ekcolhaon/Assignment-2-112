from django.urls import path
from .views import HomePageView, AbouPageView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AbouPageView.as_view(), name='about'),
]
