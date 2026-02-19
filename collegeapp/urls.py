from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Department page
    path('department/<str:dept_name>/', views.department, name='department'),
]
