from django.db import models


class Dish(models.Model):
    name = models.CharField(max_length=100, verbose_name='美食名称')
    ethnic = models.CharField(max_length=50, verbose_name='民族')
    region = models.CharField(max_length=100, verbose_name='地区')
    description = models.TextField(blank=True, verbose_name='简介')
    video_url = models.URLField(blank=True, null=True, verbose_name='视频链接')
    image_url = models.URLField(blank=True, null=True, verbose_name='图片链接')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dishes'
        verbose_name = '非遗美食'
        verbose_name_plural = verbose_name
        app_label = 'knowledge'

    def __str__(self):
        return self.name


class Node(models.Model):
    NODE_TYPES = [
        ('ethnic', '民族'),
        ('region', '地域'),
        ('ingredient', '食材'),
        ('technique', '技法'),
        ('custom', '习俗'),
        ('legend', '传说'),
        ('history', '历史渊源'),
    ]
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE, related_name='nodes')
    name = models.CharField(max_length=100, verbose_name='节点名称')
    node_type = models.CharField(max_length=20, choices=NODE_TYPES, verbose_name='节点类型')
    description = models.TextField(blank=True, verbose_name='描述')
    detail = models.TextField(blank=True, verbose_name='详细信息')

    class Meta:
        db_table = 'nodes'
        verbose_name = '关联节点'
        verbose_name_plural = verbose_name
        app_label = 'knowledge'

    def __str__(self):
        return f"{self.dish.name} - {self.name}"


class Relationship(models.Model):
    RELATION_TYPES = [
        ('belongs_to', '属于'),
        ('originates_from', '源于'),
        ('uses', '使用'),
        ('requires', '需要'),
        ('associated_with', '关联'),
        ('descended_from', '演变自'),
        ('related_to', '相关'),
    ]
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE, related_name='relationships')
    from_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name='outgoing_relations', verbose_name='起始节点')
    to_node = models.ForeignKey(Node, on_delete=models.CASCADE, related_name='incoming_relations', verbose_name='目标节点')
    relation_type = models.CharField(max_length=30, choices=RELATION_TYPES, verbose_name='关系类型')
    description = models.CharField(max_length=200, blank=True, verbose_name='关系描述')

    class Meta:
        db_table = 'relationships'
        verbose_name = '关系'
        verbose_name_plural = verbose_name
        app_label = 'knowledge'

    def __str__(self):
        return f"{self.from_node.name} --{self.relation_type}--> {self.to_node.name}"
