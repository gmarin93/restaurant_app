from rest_framework import routers
from ..views import CategoryViewSet, MenuItemViewSet, OrderItemViewSet, OrderViewSet, TableViewSet, UserViewSet

router = routers.DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'menu-items', MenuItemViewSet)
router.register(r'order-items', OrderItemViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'tables', TableViewSet)
router.register(r'users', UserViewSet)

urlpatterns = router.urls