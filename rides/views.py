from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Ride
from drivers.models import Driver
from users.models import User


class CreateRideView(APIView):

    def find_available_driver(self):
        return Driver.objects.filter(is_available=True).first()

    def post(self, request):
        data = request.data

        try:
            passenger = User.objects.get(id=data['passenger'])
        except User.DoesNotExist:
            return Response({"error": "Passenger not found"}, status=400)

        # 1. Create ride
        ride = Ride.objects.create(
            passenger=passenger,
            pickup_location=data['pickup_location'],
            destination=data['destination'],
            distance=data['distance'],
            fare=data['fare'],
            status='pending'
        )

        # 2. Find driver
        driver = self.find_available_driver()

        # 3. Assign driver if found
        if driver:
            ride.driver = driver.user
            ride.status = "accepted"
            ride.save()

            driver.is_available = False
            driver.save()

            return Response({
                "message": "Driver assigned successfully",
                "ride_id": ride.id,
                "driver": driver.user.username,
                "status": ride.status
            })

        # 4. No driver available
        return Response({
            "message": "No available drivers",
            "ride_id": ride.id,
            "status": ride.status
        })