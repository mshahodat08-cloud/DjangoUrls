from django.urls import path
from .views import kitoblar, talabalar, kurslar

urlpatterns = [
    path('kitoblar/', kitoblar),
    path('talabalar/', talabalar),
    path('kurslar/', kurslar),
]