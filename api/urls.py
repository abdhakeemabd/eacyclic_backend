from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (ProductViewSet, ProductImageView, OrderViewSet, ContactViewSet, DeliveryViewSet, 
                    CartViewSet, AuthView, UserProfileView, AnalyticsViewSet, 
                    AdminLoginView, AdminLogoutView, AdminLogoutAllView, ChangePasswordView,
                    HealthCheckView, LocationListView)
from .sitemap import sitemap_products_view

router = DefaultRouter(trailing_slash=False)
router.register(r'products', ProductViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'contacts', ContactViewSet)
router.register(r'deliveries', DeliveryViewSet)
router.register(r'analytics', AnalyticsViewSet, basename='analytics')

urlpatterns = [
    path('health', HealthCheckView.as_view(), name='api_health'),
    path('health/', HealthCheckView.as_view(), name='api_health_slash'),
    path('locations', LocationListView.as_view(), name='api_locations'),
    path('locations/', LocationListView.as_view(), name='api_locations_slash'),
    path('products/<int:pk>/image', ProductImageView.as_view(), name='product_image'),
    path('products/<int:pk>/image/', ProductImageView.as_view(), name='product_image_slash'),
    path('products/<int:pk>/gallery/<int:idx>', ProductImageView.as_view(), name='product_gallery_image'),
    path('products/<int:pk>/gallery/<int:idx>/', ProductImageView.as_view(), name='product_gallery_image_slash'),
    path('', include(router.urls)),
    
    # Cart custom paths
    path('cart', CartViewSet.as_view({'get': 'list'})),
    path('cart/add', CartViewSet.as_view({'post': 'add'})),
    path('cart/clear', CartViewSet.as_view({'delete': 'clear'})),
    path('cart/<int:pk>', CartViewSet.as_view({'put': 'update_item', 'delete': 'destroy_item'})),
    
    # Auth paths
    path('auth/<str:action>', AuthView.as_view()),
    path('auth/<str:action>/', AuthView.as_view()),
    
    # User Profile path
    path('user/profile', UserProfileView.as_view()),

    # Admin login, logout & password management
    path('admin/login', AdminLoginView.as_view()),
    path('admin/login/', AdminLoginView.as_view()),
    path('admin/logout', AdminLogoutView.as_view()),
    path('admin/logout/', AdminLogoutView.as_view()),
    path('admin/logout-all', AdminLogoutAllView.as_view()),
    path('admin/logout-all/', AdminLogoutAllView.as_view()),
    path('admin/change-password', ChangePasswordView.as_view()),
    path('admin/change-password/', ChangePasswordView.as_view()),

    # Dynamic Product Sitemap (for Google indexing of all products)
    path('sitemap-products/', sitemap_products_view, name='sitemap_products'),
]
