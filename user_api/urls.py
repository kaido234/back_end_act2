
from rest_framework.routers import DefaultRouter
from .views import UserRegistrationViewSet
router = DefaultRouter()
router.register('users', UserRegistrationViewSet)

urlpatterns = router.urls