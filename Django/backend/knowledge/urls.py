from django.urls import path
from . import views

urlpatterns = [
    path('graph/<int:dish_id>/', views.get_dish_graph, name='dish_graph'),
    path('dishes/', views.get_all_dishes, name='all_dishes'),
    path('init/', views.init_sample_data, name='init_data'),
]
