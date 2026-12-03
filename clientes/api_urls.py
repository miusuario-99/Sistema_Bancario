from rest_framework.routers import DefaultRouter
from .views import ClienteViewSet

router = DefaultRouter()
router.register(r"clientes", ClienteViewSet, basename="api-clientes")

urlpatterns = router.urls
