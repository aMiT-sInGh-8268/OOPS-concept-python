
from django.contrib import admin
from django.urls import path, include
from Student import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('Student/', include('Student.urls')),
    path('', views.StudentListView.as_view(), name='home'),
]
