from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views


router = DefaultRouter()

router.register(
    'menu',
    views.MenuItemViewSet,
    basename='menu'
)


urlpatterns = [
    path('', views.menu_list, name='menu_list'),
    path('add/', views.menu_add, name='menu_add'),
    path('edit/<int:pk>/', views.menu_edit, name='menu_edit'),
    path('delete/<int:pk>/', views.menu_delete, name='menu_delete'),
    path('api/', include(router.urls)),
]