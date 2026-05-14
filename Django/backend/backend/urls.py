from django.contrib import admin
from django.urls import path, include
from knowledge_graph import get_all_dishes, get_echarts_graph

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/user/', include('user.urls')),
    path('api/knowledge/dishes/', get_all_dishes, name='all_dishes'),
    path('api/knowledge/graph/<int:dish_id>/', get_echarts_graph, name='dish_graph'),
    path('api/knowledge/graph/', get_echarts_graph, {'dish_id': 1}, name='default_graph'),#酸菜鱼默认
]
