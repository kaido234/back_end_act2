# user_api/views.py

from rest_framework import viewsets
from .models import UserRegistration
from .serializers import UserRegistrationSerializer

# ViewSet handles List, Retrieve, Create, Update, Destroy (CRUD) operations automatically
class UserRegistrationViewSet(viewsets.ModelViewSet):
    queryset = UserRegistration.objects.all().order_by('id')
    serializer_class = UserRegistrationSerializer