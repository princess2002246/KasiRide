from django.urls import path, include
from django.contrib import admin
from django.http import JsonResponse


def home(request):
    return JsonResponse({"message": "Kasi Ride API Running 🚗"})


urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),

    path('api/users/', include('users.urls')),
    path('api/rides/', include('rides.urls')),
]