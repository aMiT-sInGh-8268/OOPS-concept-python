from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('members', views.MemberViewSet)

urlpatterns = [
    path('', views.member_list, name='member_list'),
    path('add/', views.member_create, name='member_add'),
    path('edit/<int:id>/', views.member_update, name='member_edit'),
    path('delete/<int:id>/', views.member_delete, name='member_delete'),

    path('api/', include(router.urls)),
]