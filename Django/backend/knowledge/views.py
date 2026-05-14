from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.management import call_command
from .models import Dish, Node, Relationship
import json


@csrf_exempt
def get_dish_graph(request, dish_id):
    try:
        dish = Dish.objects.get(id=dish_id)
        nodes = dish.nodes.all()
        relationships = dish.relationships.all()

        graph_data = {
            'nodes': [],
            'links': [],
            'categories': [
                {'name': '美食'},
                {'name': '民族'},
                {'name': '地域'},
                {'name': '食材'},
                {'name': '技法'},
                {'name': '习俗'},
                {'name': '传说'},
                {'name': '历史渊源'},
            ]
        }

        center_node = {
            'id': f'dish_{dish.id}',
            'name': dish.name,
            'category': 0,
            'symbolSize': 100,
            'value': dish.name,
            'description': dish.description,
            'ethnic': dish.ethnic,
            'region': dish.region,
            'itemStyle': {'color': '#c94a3a'}
        }
        graph_data['nodes'].append(center_node)

        node_type_map = {
            'ethnic': 1,
            'region': 2,
            'ingredient': 3,
            'technique': 4,
            'custom': 5,
            'legend': 6,
            'history': 7,
        }

        node_colors = {
            'ethnic': '#e6c45a',
            'region': '#3d8c6a',
            'ingredient': '#7cb342',
            'technique': '#ff7043',
            'custom': '#ab47bc',
            'legend': '#ffca28',
            'history': '#5c6bc0',
        }

        for node in nodes:
            node_data = {
                'id': f'node_{node.id}',
                'name': node.name,
                'category': node_type_map.get(node.node_type, 0),
                'symbolSize': 60,
                'value': node.name,
                'description': node.description,
                'detail': node.detail,
                'nodeType': node.node_type,
                'itemStyle': {'color': node_colors.get(node.node_type, '#999')}
            }
            graph_data['nodes'].append(node_data)

        for rel in relationships:
            link_data = {
                'source': f'node_{rel.from_node_id}',
                'target': f'node_{rel.to_node_id}',
                'name': rel.get_relation_type_display(),
                'description': rel.description,
                'lineStyle': {'color': '#d4af37', 'width': 2}
            }
            graph_data['links'].append(link_data)

        return JsonResponse({'code': 200, 'data': graph_data})
    except Dish.DoesNotExist:
        return JsonResponse({'code': 404, 'msg': '美食不存在'})


@csrf_exempt
def get_all_dishes(request):
    dishes = Dish.objects.all()
    data = [{'id': d.id, 'name': d.name, 'ethnic': d.ethnic, 'region': d.region} for d in dishes]
    return JsonResponse({'code': 200, 'data': data})


@csrf_exempt
def init_sample_data(request):
    if request.method == 'POST':
        dish, created = Dish.objects.get_or_create(
            name='酸菜鱼',
            defaults={
                'ethnic': '川菜',
                'region': '四川',
                'description': '酸菜鱼是四川传统的非遗美食，以酸菜和鲜鱼为主料，汤鲜味美，酸辣可口。'
            }
        )

        if created:
            Node.objects.create(
                dish=dish, name='汉族', node_type='ethnic',
                description='酸菜鱼主要流行于汉族地区,当然也有苗族特色的酸菜鱼', detail='汉族是中国的主体民族'
            )
            Node.objects.create(
                dish=dish, name='四川盆地', node_type='region',
                description='酸菜鱼发源于四川盆地', detail='四川盆地气候湿润，适合腌制酸菜'
            )
            Node.objects.create(
                dish=dish, name='鲜鱼', node_type='ingredient',
                description='选用新鲜草鱼或黑鱼', detail='肉质鲜嫩，营养丰富'
            )
            Node.objects.create(
                dish=dish, name='酸菜', node_type='ingredient',
                description='四川泡酸菜', detail='酸香扑鼻，开胃健脾'
            )
            Node.objects.create(
                dish=dish, name='水煮技法', node_type='technique',
                description='四川经典烹饪技法', detail='水煮沸腾，快速锁鲜'
            )
            Node.objects.create(
                dish=dish, name='腌菜习俗', node_type='custom',
                description='四川人冬季腌菜习俗', detail='冬季腌制酸菜，保存蔬菜'
            )
            Node.objects.create(
                dish=dish, name='鱼跃龙门', node_type='legend',
                description='酸菜鱼谐音"余"寓意年年有余', detail='年夜饭必备，象征吉祥'
            )
            Node.objects.create(
                dish=dish, name='川菜历史', node_type='history',
                description='川菜起源于古代巴蜀', detail='川菜是中国八大菜系之一'
            )

            nodes = list(dish.nodes.all())
            if len(nodes) >= 4:
                Relationship.objects.create(
                    dish=dish, from_node=nodes[0], to_node=nodes[1],
                    relation_type='originates_from', description='起源于四川盆地'
                )
                Relationship.objects.create(
                    dish=dish, from_node=dish, to_node=nodes[2],
                    relation_type='uses', description='使用鲜鱼为主料'
                )
                Relationship.objects.create(
                    dish=dish, from_node=dish, to_node=nodes[3],
                    relation_type='uses', description='使用酸菜调味'
                )
                Relationship.objects.create(
                    dish=dish, from_node=dish, to_node=nodes[4],
                    relation_type='requires', description='采用水煮技法'
                )
                Relationship.objects.create(
                    dish=dish, from_node=nodes[5], to_node=nodes[3],
                    relation_type='associated_with', description='腌菜习俗相关'
                )

        return JsonResponse({'code': 200, 'msg': '示例数据初始化成功', 'dish_id': dish.id})

    return JsonResponse({'code': 400, 'msg': '仅支持POST请求'})
