from django.urls import path
from .views import home, listings

urlpatterns = [
    path('', home, name='home'),
    path('listings/', listings, name='listings'),
]
