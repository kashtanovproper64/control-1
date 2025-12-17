from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views, api_views

router = DefaultRouter()
router.register(r'categories', api_views.CategoryViewSet)
router.register(r'manufacturers', api_views.ManufacturerViewSet)
router.register(r'suppliers', api_views.SupplierViewSet)
router.register(r'products', api_views.ProductViewSet)

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.product_list, name='product_list'),
    path('product/create/', views.product_create, name='product_create'),
    path('product/<int:pk>/update/', views.product_update, name='product_update'),
    path('product/<int:pk>/delete/', views.product_delete, name='product_delete'),
    path('api/', include(router.urls)),
]
