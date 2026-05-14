from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# 静态知识图谱数据 - 以酸菜鱼为例
KNOWLEDGE_GRAPH = {
    'dish': {
        'id': 1,
        'name': '酸菜鱼',
        'ethnic': '川菜',
        'region': '四川',
        'description': '酸菜鱼是四川传统的非遗美食，以酸菜和鲜鱼为主料，汤鲜味美，酸辣可口。'
    },
    'nodes': [
        {'id': 'n1', 'name': '汉族', 'type': 'ethnic', 'description': '汉族是中国的主体民族', 'detail': '汉族是中国56个民族中人口最多的民族，主要分布在汉族地区'},
        {'id': 'n2', 'name': '四川盆地', 'type': 'region', 'description': '酸菜鱼发源于四川盆地', 'detail': '四川盆地气候湿润，物产丰富，是川菜的发源地'},
        {'id': 'n3', 'name': '鲜鱼', 'type': 'ingredient', 'description': '选用新鲜草鱼或黑鱼', 'detail': '肉质鲜嫩，营养丰富，富含蛋白质'},
        {'id': 'n4', 'name': '酸菜', 'type': 'ingredient', 'description': '四川泡酸菜', 'detail': '酸香扑鼻，开胃健脾，由芥菜腌制而成'},
        {'id': 'n5', 'name': '水煮技法', 'type': 'technique', 'description': '四川经典烹饪技法', 'detail': '水煮沸腾，快速锁鲜，保持鱼肉嫩滑'},
        {'id': 'n6', 'name': '腌菜习俗', 'type': 'custom', 'description': '四川人冬季腌菜习俗', 'detail': '冬季腌制酸菜，保存蔬菜，是四川人民的传统'},
        {'id': 'n7', 'name': '鱼跃龙门', 'type': 'legend', 'description': '酸菜鱼谐音"余"寓意年年有余', 'detail': '年夜饭必备，象征吉祥富贵，年年有余'},
        {'id': 'n8', 'name': '川菜历史', 'type': 'history', 'description': '川菜起源于古代巴蜀', 'detail': '川菜是中国八大菜系之一，历史悠久'}
    ],
    'links': [
        {'source': 'n1', 'target': 'n2', 'relation': '起源', 'desc': '起源于四川盆地'},
        {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用鲜鱼为主料'},
        {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用酸菜调味'},
        {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用水煮技法'},
        {'source': 'n6', 'target': 'n4', 'relation': '关联', 'desc': '腌菜习俗相关'},
        {'source': 'dish', 'target': 'n7', 'relation': '寓意', 'desc': '象征年年有余'},
        {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '源于川菜历史'}
    ]
}

# 更多非遗美食数据
MORE_DISHES = [
    {
        'id': 2,
        'name': '手抓饭',
        'ethnic': '维吾尔族',
        'region': '新疆',
        'description': '手抓饭是新疆维吾尔族的传统美食，以羊肉和米饭为主料。',
        'nodes': [
            {'id': 'n1', 'name': '维吾尔族', 'type': 'ethnic', 'description': '新疆主体民族', 'detail': '维吾尔族是中国少数民族之一，主要聚居在新疆'},
            {'id': 'n2', 'name': '新疆', 'type': 'region', 'description': '古丝绸之路', 'detail': '新疆是中国西部边境地区，古代丝绸之路的重要通道'},
            {'id': 'n3', 'name': '羊肉', 'type': 'ingredient', 'description': '新疆优质羊肉', 'detail': '肉质鲜嫩，无膻味，营养丰富'},
            {'id': 'n4', 'name': '大米', 'type': 'ingredient', 'description': '长粒香米', 'detail': '颗粒分明，吸满汤汁，香气扑鼻'},
            {'id': 'n5', 'name': '焖煮技法', 'type': 'technique', 'description': '维吾尔族传统技法', 'detail': '小火慢焖，米饭吸满肉汁'},
            {'id': 'n6', 'name': '待客礼仪', 'type': 'custom', 'description': '用手抓食表示尊重', 'detail': '传统用手抓着吃，现多用勺子'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '维吾尔族特色美食'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用羊肉'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用大米'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用焖煮技法'},
            {'source': 'dish', 'target': 'n6', 'relation': '关联', 'desc': '待客礼仪相关'}
        ]
    },
    {
        'id': 3,
        'name': '竹筒饭',
        'ethnic': '傣族',
        'region': '云南',
        'description': '竹筒饭是云南傣族的传统美食，用竹筒盛装糯米烘烤而成。',
        'nodes': [
            {'id': 'n1', 'name': '傣族', 'type': 'ethnic', 'description': '云南世居民族', 'detail': '傣族主要分布在云南省西双版纳和德宏地区'},
            {'id': 'n2', 'name': '云南', 'type': 'region', 'description': '彩云之南', 'detail': '云南省是中国西南边陲，气候温暖湿润'},
            {'id': 'n3', 'name': '糯米', 'type': 'ingredient', 'description': '傣族主食', 'detail': '软糯香甜，是傣族人民的主食'},
            {'id': 'n4', 'name': '竹筒', 'type': 'ingredient', 'description': '新鲜竹子', 'detail': '选用新鲜竹子，竹香渗入饭中'},
            {'id': 'n5', 'name': '烘烤技法', 'type': 'technique', 'description': '傣族传统技法', 'detail': '明火烘烤，竹香四溢'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '傣族特色'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用糯米'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用竹筒'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用烘烤技法'}
        ]
    },
    {
        'id': 4,
        'name': '手把肉',
        'ethnic': '蒙古族',
        'region': '内蒙古',
        'description': '手把肉是内蒙古蒙古族的传统美食，将新鲜羊肉不加调味直接白煮，保留羊肉原汁原味。',
        'nodes': [
            {'id': 'n1', 'name': '蒙古族', 'type': 'ethnic', 'description': '草原民族', 'detail': '蒙古族是中国北方主要少数民族，以游牧为生，是草原文化的重要代表'},
            {'id': 'n2', 'name': '内蒙古大草原', 'type': 'region', 'description': '世界四大草原之一', 'detail': '内蒙古大草原水草丰美，自古是游牧民族繁衍生息的家园'},
            {'id': 'n3', 'name': '羊肉', 'type': 'ingredient', 'description': '草原放养羊', 'detail': '内蒙古羊以天然牧草为食，肉质鲜嫩，无膻味，营养价值极高'},
            {'id': 'n4', 'name': '马奶酒', 'type': 'ingredient', 'description': '蒙古族传统饮品', 'detail': '用马奶发酵酿制而成，是蒙古族待客的上等饮品'},
            {'id': 'n5', 'name': '白煮技法', 'type': 'technique', 'description': '蒙古族传统烹饪法', 'detail': '清水白煮，不加调味，保留羊肉最原始的鲜美'},
            {'id': 'n6', 'name': '那达慕', 'type': 'custom', 'description': '蒙古族传统节日', 'detail': '那达慕大会是蒙古族传统节日，摔跤、赛马、射箭，手把肉是盛宴必备'},
            {'id': 'n7', 'name': '成吉思汗军粮', 'type': 'legend', 'description': '手把肉的起源传说', 'detail': '相传成吉思汗统一蒙古时，将士们以手把肉为食，方便快捷，流传至今'},
            {'id': 'n8', 'name': '游牧文化', 'type': 'history', 'description': '草原文明的传承', 'detail': '手把肉承载着千年游牧文化，是蒙古族饮食文化的重要象征'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '蒙古族传统美食'},
            {'source': 'n2', 'target': 'n1', 'relation': '养育', 'desc': '草原养育了蒙古族'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用草原羊肉'},
            {'source': 'dish', 'target': 'n4', 'relation': '搭配', 'desc': '配马奶酒食用'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用白煮技法'},
            {'source': 'n6', 'target': 'dish', 'relation': '必备', 'desc': '那达慕盛宴必备'},
            {'source': 'dish', 'target': 'n7', 'relation': '源于', 'desc': '源于古代军粮'},
            {'source': 'dish', 'target': 'n8', 'relation': '承载', 'desc': '承载游牧文化'}
        ]
    },
    {
        'id': 5,
        'name': '酥油茶',
        'ethnic': '藏族',
        'region': '西藏',
        'description': '酥油茶是西藏藏族的传统饮品，以酥油、茶叶和盐混合打制而成，是藏族人每日必备的饮品。',
        'nodes': [
            {'id': 'n1', 'name': '藏族', 'type': 'ethnic', 'description': '世界屋脊的民族', 'detail': '藏族主要分布在青藏高原，是世界上居住海拔最高的民族之一'},
            {'id': 'n2', 'name': '青藏高原', 'type': 'region', 'description': '世界第三极', 'detail': '青藏高原平均海拔4000米以上，气候寒冷，造就独特的饮食文化'},
            {'id': 'n3', 'name': '酥油', 'type': 'ingredient', 'description': '牦牛牛奶提取', 'detail': '从牦牛奶中提炼的油脂，色泽金黄，是藏族特有的食材'},
            {'id': 'n4', 'name': '砖茶', 'type': 'ingredient', 'description': '藏区特有用茶', 'detail': '将茶叶压成砖块状，便于运输和保存，耐煮味浓'},
            {'id': 'n5', 'name': '盐', 'type': 'ingredient', 'description': '调味必备', 'detail': '藏区传统酥油茶喜咸，加盐可增添风味并补充盐分'},
            {'id': 'n6', 'name': '打制技法', 'type': 'technique', 'description': '藏式打茶法', 'detail': '将酥油、茶叶、盐放入酥油桶中反复搅打，使三者完全融合'},
            {'id': 'n7', 'name': '敬客礼仪', 'type': 'custom', 'description': '藏族人待客之道', 'detail': '客人进屋，主人必献酥油茶，客人需喝三杯以示感谢与尊重'},
            {'id': 'n8', 'name': '文成公主', 'type': 'legend', 'description': '酥油茶的传说', 'detail': '相传文成公主进藏时，将中原茶与藏区酥油结合，创制了酥油茶'},
            {'id': 'n9', 'name': '茶马古道', 'type': 'history', 'description': '藏汉交流的历史', 'detail': '酥油茶见证了藏汉民族千年交流融合的历史，是民族团结的象征'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '藏族日常饮品'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自青藏高原'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用酥油'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用砖茶'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入盐调味'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用打制技法'},
            {'source': 'n7', 'target': 'dish', 'relation': '承载', 'desc': '承载待客礼仪'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '与文成公主相关'},
            {'source': 'dish', 'target': 'n9', 'relation': '见证', 'desc': '见证茶马古道历史'}
        ]
    },
    {
        'id': 6,
        'name': '酸汤鱼',
        'ethnic': '苗族',
        'region': '贵州',
        'description': '酸汤鱼是贵州苗族的传统美食，以酸汤为底煮食鲜鱼，酸辣开胃，是苗族逢年过节待客的必备佳肴。',
        'nodes': [
            {'id': 'n1', 'name': '苗族', 'type': 'ethnic', 'description': '古老的农耕民族', 'detail': '苗族是中国古老的民族之一，以农耕为生，创造了独特的酸食文化'},
            {'id': 'n2', 'name': '贵州黔东南', 'type': 'region', 'description': '苗族主要聚居地', 'detail': '黔东南苗族侗族自治州是苗族最大的聚居区，山清水秀'},
            {'id': 'n3', 'name': '稻花鱼', 'type': 'ingredient', 'description': '稻田里养的鱼', 'detail': '在稻田中放养的鲤鱼或草鱼，肉质细嫩，带有淡淡稻香'},
            {'id': 'n4', 'name': '米酸汤', 'type': 'ingredient', 'description': '苗家自然发酵酸汤', 'detail': '用米汤自然发酵而成的酸汤，是苗族酸食文化的核心'},
            {'id': 'n5', 'name': '糟辣椒', 'type': 'ingredient', 'description': '贵州特色辣椒', 'detail': '用新鲜红辣椒剁碎发酵而成，香辣带酸，开胃提鲜'},
            {'id': 'n6', 'name': '酸煮技法', 'type': 'technique', 'description': '苗族独特烹饪法', 'detail': '以酸汤为底，小火慢煮，让鱼肉充分吸收酸辣滋味'},
            {'id': 'n7', 'name': '酸食习俗', 'type': 'custom', 'description': '苗族"三天不吃酸，走路打偏偏"', 'detail': '苗族有悠久的酸食传统，"酸"是苗家饮食文化的灵魂'},
            {'id': 'n8', 'name': '苗族古歌', 'type': 'legend', 'description': '酸汤的起源传说', 'detail': '苗族古歌传唱：远古时期，苗家祖先以酸汤治愈疾病，酸汤从此代代相传'},
            {'id': 'n9', 'name': '苗族迁徙史', 'type': 'history', 'description': '酸食文化的由来', 'detail': '苗族历史上经历多次迁徙，酸食便于保存携带，成为独特的饮食记忆'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '苗族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自黔东南'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用稻花鱼'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用米酸汤'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入糟辣椒'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用酸煮技法'},
            {'source': 'n7', 'target': 'dish', 'relation': '关联', 'desc': '酸食习俗代表'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '源于苗族古歌'},
            {'source': 'dish', 'target': 'n9', 'relation': '承载', 'desc': '承载迁徙历史'}
        ]
    },
    {
        'id': 7,
        'name': '清真八大碗',
        'ethnic': '回族',
        'region': '宁夏',
        'description': '清真八大碗是宁夏回族的传统宴席菜，以八种蒸碗菜为主，讲究荤素搭配，营养丰富，是回族待客的最高礼遇。',
        'nodes': [
            {'id': 'n1', 'name': '回族', 'type': 'ethnic', 'description': '信仰伊斯兰教的民族', 'detail': '回族是中国分布最广的少数民族之一，信仰伊斯兰教，饮食讲究清真'},
            {'id': 'n2', 'name': '宁夏', 'type': 'region', 'description': '回族主要聚居区', 'detail': '宁夏回族自治区是全国回族最大聚居地，被誉为"中国的穆斯林之乡"'},
            {'id': 'n3', 'name': '牛羊肉', 'type': 'ingredient', 'description': '清真主食材', 'detail': '回族只食用阿訇屠宰的牛羊肉，肉质鲜嫩，是八大碗的主角'},
            {'id': 'n4', 'name': '面粉', 'type': 'ingredient', 'description': '面食为主', 'detail': '宁夏面粉品质优良，用于制作各种蒸碗中的面食配菜'},
            {'id': 'n5', 'name': '枸杞', 'type': 'ingredient', 'description': '宁夏特产', 'detail': '宁夏枸杞天下闻名，八大碗中常加入枸杞，养生滋补'},
            {'id': 'n6', 'name': '蒸碗技法', 'type': 'technique', 'description': '回族传统蒸法', 'detail': '将食材装碗后上笼蒸制，大火猛蒸，小火慢煨，酥烂入味'},
            {'id': 'n7', 'name': '开斋节', 'type': 'custom', 'description': '回族重要节日', 'detail': '开斋节是回族最重要的节日之一，八大碗是节日宴席的必备菜肴'},
            {'id': 'n8', 'name': '郑和下西洋', 'type': 'legend', 'description': '回族与航海传说', 'detail': '明代郑和是回族人，七下西洋将回族饮食文化传播海外'},
            {'id': 'n9', 'name': '丝路饮食交流', 'type': 'history', 'description': '东西方饮食融合', 'detail': '回族先民曾是古丝绸之路的重要商旅，八大碗融合了中亚与中原的饮食精华'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '回族传统宴席'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自宁夏'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用牛羊肉'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用面粉'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入枸杞'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用蒸碗技法'},
            {'source': 'n7', 'target': 'dish', 'relation': '必备', 'desc': '开斋节必备'},
            {'source': 'dish', 'target': 'n8', 'relation': '关联', 'desc': '与郑和相关'},
            {'source': 'dish', 'target': 'n9', 'relation': '见证', 'desc': '见证丝路交流'}
        ]
    },
    {
        'id': 8,
        'name': '泡菜',
        'ethnic': '朝鲜族',
        'region': '吉林',
        'description': '泡菜是东北朝鲜族的传统美食，以白菜为主料经盐渍、发酵而成，酸辣爽口，是朝鲜族餐桌上不可或缺的日常食品。',
        'nodes': [
            {'id': 'n1', 'name': '朝鲜族', 'type': 'ethnic', 'description': '跨境而居的民族', 'detail': '朝鲜族主要分布在中国东北吉林省延边地区，与朝鲜半岛同根同源'},
            {'id': 'n2', 'name': '延边', 'type': 'region', 'description': '中国朝鲜族最大聚居地', 'detail': '延边朝鲜族自治州位于吉林省东部，长白山脚下，气候寒冷'},
            {'id': 'n3', 'name': '白菜', 'type': 'ingredient', 'description': '秋白菜为主', 'detail': '选用延边地区秋季收获的白菜，叶多帮厚，适合腌制'},
            {'id': 'n4', 'name': '辣椒面', 'type': 'ingredient', 'description': '朝鲜族辣味灵魂', 'detail': '朝鲜族泡菜的辣味来自辣椒面，是决定泡菜风味的关键'},
            {'id': 'n5', 'name': '鱼露', 'type': 'ingredient', 'description': '提鲜调味', 'detail': '用小鱼虾发酵酿制的鱼露，是朝鲜族泡菜独有的鲜味来源'},
            {'id': 'n6', 'name': '陶缸发酵', 'type': 'technique', 'description': '传统发酵工艺', 'detail': '将拌好的泡菜装入陶缸，发酵数周以上，时间越长味道越醇'},
            {'id': 'n7', 'name': '越冬习俗', 'type': 'custom', 'description': '朝鲜族冬季储菜', 'detail': '每到秋天，朝鲜族家家户户腌制大量泡菜，准备过冬，这是延续千年的传统'},
            {'id': 'n8', 'name': '母系相传', 'type': 'legend', 'description': '泡菜秘方的传说', 'detail': '朝鲜族泡菜腌制方法由母亲传给女儿，秘方代代相传，是家族记忆的载体'},
            {'id': 'n9', 'name': '朝鲜族迁入史', 'type': 'history', 'description': '泡菜文化的传播', 'detail': '19世纪中叶，朝鲜族先民迁入中国东北，将泡菜制作技艺带到中国'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '朝鲜族日常美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自延边地区'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用白菜'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '加入辣椒面'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入鱼露'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用陶缸发酵'},
            {'source': 'n7', 'target': 'dish', 'relation': '关联', 'desc': '越冬必备'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '母系家族传承'},
            {'source': 'dish', 'target': 'n9', 'relation': '见证', 'desc': '见证民族迁入史'}
        ]
    },
    {
        'id': 9,
        'name': '马肠',
        'ethnic': '哈萨克族',
        'region': '新疆',
        'description': '马肠是新疆哈萨克族的传统美食，将马肉腌制后灌入马肠中熏制而成，肉质紧密，香气浓郁，是哈萨克族待客的上等佳肴。',
        'nodes': [
            {'id': 'n1', 'name': '哈萨克族', 'type': 'ethnic', 'description': '马背上的民族', 'detail': '哈萨克族是新疆主要少数民族之一，世世代代以游牧为生，马是民族象征'},
            {'id': 'n2', 'name': '阿勒泰', 'type': 'region', 'description': '哈萨克族主要聚居地', 'detail': '阿勒泰地区位于新疆北部，水草丰美，是优良的牧场'},
            {'id': 'n3', 'name': '马肉', 'type': 'ingredient', 'description': '哈萨克族主要肉食', 'detail': '马肉高蛋白低脂肪，肉质紧实，富有嚼劲，是哈萨克族珍贵的食材'},
            {'id': 'n4', 'name': '盐', 'type': 'ingredient', 'description': '腌制调味', 'detail': '哈萨克族用粗盐腌制马肉，是最传统也最关键的调味'},
            {'id': 'n5', 'name': '香料', 'type': 'ingredient', 'description': '草原香料', 'detail': '采用草原上的野葱、山椒等天然香料，增添独特风味'},
            {'id': 'n6', 'name': '熏制技法', 'type': 'technique', 'description': '哈萨克族传统技法', 'detail': '将马肉灌入马肠后，用松木或果木慢火熏制，熏香入肉'},
            {'id': 'n7', 'name': '叼羊比赛', 'type': 'custom', 'description': '哈萨克族马上竞技', 'detail': '叼羊是哈萨克族传统体育项目，赛后共享马肠是最高荣誉'},
            {'id': 'n8', 'name': '阿勒泰马王', 'type': 'legend', 'description': '马肠的传说', 'detail': '相传古代阿勒泰有一位马王，他的马肠被牧民争相模仿，从此代代相传'},
            {'id': 'n9', 'name': '游牧千年', 'type': 'history', 'description': '马背文化的传承', 'detail': '哈萨克族马肠承载着千年游牧文明的智慧，是马背文化的重要符号'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '哈萨克族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自阿勒泰'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用马肉'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '用盐腌制'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入香料'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用熏制技法'},
            {'source': 'n7', 'target': 'dish', 'relation': '关联', 'desc': '叼羊赛必备'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '源于马王传说'},
            {'source': 'dish', 'target': 'n9', 'relation': '传承', 'desc': '传承游牧文化'}
        ]
    },
    {
        'id': 10,
        'name': '坨坨肉',
        'ethnic': '彝族',
        'region': '四川',
        'description': '坨坨肉是四川凉山彝族的传统美食，将猪肉切成大块白水煮熟，肥而不腻，是彝族重大节日和待客的必备菜肴。',
        'nodes': [
            {'id': 'n1', 'name': '彝族', 'type': 'ethnic', 'description': '古老的山地民族', 'detail': '彝族是中国西南地区古老的少数民族，主要分布在四川、云南、贵州等地'},
            {'id': 'n2', 'name': '凉山', 'type': 'region', 'description': '中国最大的彝族聚居区', 'detail': '凉山彝族自治州位于四川省西南部，是中国最大的彝族聚居地'},
            {'id': 'n3', 'name': '猪肉', 'type': 'ingredient', 'description': '彝家年猪', 'detail': '彝族有杀年猪的习俗，选用自家养的土猪，肉质香浓'},
            {'id': 'n4', 'name': '花椒', 'type': 'ingredient', 'description': '大凉山花椒', 'detail': '凉山地区特产花椒，麻香浓郁，是坨坨肉的必备调料'},
            {'id': 'n5', 'name': '蒜', 'type': 'ingredient', 'description': '去腥提香', 'detail': '彝族烹饪常用大蒜，去腥提香，增添风味'},
            {'id': 'n6', 'name': '白煮技法', 'type': 'technique', 'description': '彝族传统烹饪法', 'detail': '大块猪肉白水煮熟，不加过多调味，保持肉的原香'},
            {'id': 'n7', 'name': '火把节', 'type': 'custom', 'description': '彝族最盛大的节日', 'detail': '火把节是彝族最重要的节日，全寨宰牛杀羊，坨坨肉是盛宴主角'},
            {'id': 'n8', 'name': '古侯谱系', 'type': 'legend', 'description': '坨坨肉与祖先', 'detail': '彝族谚语"坨坨肉在手，祖先在心头"，坨坨肉是祭祀祖先的必备'},
            {'id': 'n9', 'name': '凉山奴隶制终结', 'type': 'history', 'description': '从奴隶制到新时代', 'detail': '坨坨肉见证了凉山彝族从奴隶社会迈入社会主义新生活的历史巨变'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '彝族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自凉山'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用猪肉'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '加入花椒'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入大蒜'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用白煮技法'},
            {'source': 'n7', 'target': 'dish', 'relation': '必备', 'desc': '火把节必备'},
            {'source': 'dish', 'target': 'n8', 'relation': '关联', 'desc': '与祖先祭祀相关'},
            {'source': 'dish', 'target': 'n9', 'relation': '见证', 'desc': '见证历史变迁'}
        ]
    },
    {
        'id': 11,
        'name': '五色糯米饭',
        'ethnic': '壮族',
        'region': '广西',
        'description': '五色糯米饭是广西壮族的传统美食，以天然植物染色蒸制而成，分为黑、红、黄、白、紫五色，是壮族三月三歌圩节的必备美食。',
        'nodes': [
            {'id': 'n1', 'name': '壮族', 'type': 'ethnic', 'description': '中国人口最多的少数民族', 'detail': '壮族是中国55个少数民族中人口最多的民族，主要聚居在广西'},
            {'id': 'n2', 'name': '广西', 'type': 'region', 'description': '壮族主要聚居地', 'detail': '广西壮族自治区是中国壮族最大的聚居地，山水秀丽'},
            {'id': 'n3', 'name': '糯米', 'type': 'ingredient', 'description': '壮族主食', 'detail': '糯米是壮族稻作文化的重要产物，分为黑、红、黄、白、紫五色'},
            {'id': 'n4', 'name': '枫叶', 'type': 'ingredient', 'description': '黑色染料', 'detail': '用新鲜枫叶煮水浸染糯米，得到纯天然的黑色'},
            {'id': 'n5', 'name': '红蓝草', 'type': 'ingredient', 'description': '红色染料', 'detail': '红蓝草煮水浸染糯米，得到喜庆的红色'},
            {'id': 'n6', 'name': '黄姜', 'type': 'ingredient', 'description': '黄色染料', 'detail': '黄姜捣碎取汁，染出明亮的黄色'},
            {'id': 'n7', 'name': '蒸制技法', 'type': 'technique', 'description': '壮族传统蒸法', 'detail': '将染色糯米沥干后上笼蒸制，米饭软糯，色彩鲜艳'},
            {'id': 'n8', 'name': '三月三歌圩', 'type': 'custom', 'description': '壮族最盛大的节日', 'detail': '每年农历三月初三，壮族举行歌圩活动，五色糯米饭是节日必备'},
            {'id': 'n9', 'name': '布洛陀', 'type': 'legend', 'description': '壮族创世神话', 'detail': '相传布洛陀神创造壮族，五色对应五谷，象征丰收与吉祥'},
            {'id': 'n10', 'name': '稻作文明', 'type': 'history', 'description': '壮族万年稻作文化', 'detail': '壮族是最早栽培水稻的民族之一，五色饭承载着深厚的稻作文明记忆'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '壮族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自广西'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用糯米'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '用枫叶染黑'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '用红蓝草染红'},
            {'source': 'dish', 'target': 'n6', 'relation': '使用', 'desc': '用黄姜染黄'},
            {'source': 'dish', 'target': 'n7', 'relation': '采用', 'desc': '采用蒸制技法'},
            {'source': 'n8', 'target': 'dish', 'relation': '必备', 'desc': '三月三必备'},
            {'source': 'dish', 'target': 'n9', 'relation': '源于', 'desc': '与布洛陀相关'},
            {'source': 'dish', 'target': 'n10', 'relation': '承载', 'desc': '承载稻作文明'}
        ]
    },
    {
        'id': 12,
        'name': '萨其马',
        'ethnic': '满族',
        'region': '辽宁',
        'description': '萨其马是东北满族的传统点心，以面粉、鸡蛋和糖为主料，油炸后裹以糖浆，切块而成，香甜酥脆，是满族入关后传播最广的美食之一。',
        'nodes': [
            {'id': 'n1', 'name': '满族', 'type': 'ethnic', 'description': '建立清朝的民族', 'detail': '满族起源于东北女真族，建立了清朝，是中国历史上重要的民族'},
            {'id': 'n2', 'name': '辽宁', 'type': 'region', 'description': '满族发源地', 'detail': '辽宁省是满族主要发源地，满族入关前长期生活在白山黑水之间'},
            {'id': 'n3', 'name': '面粉', 'type': 'ingredient', 'description': '满族主食原料', 'detail': '面粉是满族面食文化的基础，萨其马以优质面粉为主料'},
            {'id': 'n4', 'name': '鸡蛋', 'type': 'ingredient', 'description': '增加酥脆口感', 'detail': '鸡蛋使面团更加松软，油炸后形成酥脆口感'},
            {'id': 'n5', 'name': '蜂蜜', 'type': 'ingredient', 'description': '满族特产甜味剂', 'detail': '蜂蜜是满族地区特产，用于调制糖浆，增添天然甜香'},
            {'id': 'n6', 'name': '油炸技法', 'type': 'technique', 'description': '满族传统面点技法', 'detail': '将面团切条油炸，炸至金黄酥脆，再裹以糖浆'},
            {'id': 'n7', 'name': '满汉全席', 'type': 'custom', 'description': '满族宫廷盛宴', 'detail': '萨其马是满汉全席中的经典点心，象征满族饮食文化的精华'},
            {'id': 'n8', 'name': '努尔哈赤命名', 'type': 'legend', 'description': '萨其马的传说', 'detail': '相传努尔哈赤行军时，将领以点心犒军，因无名字，努尔哈赤赐名"萨其马"'},
            {'id': 'n9', 'name': '满族入关', 'type': 'history', 'description': '满族饮食文化传播', 'detail': '清朝入关后，满族点心随之传入中原，萨其马成为全国知名糕点'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '满族传统点心'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自辽宁'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用面粉'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '加入鸡蛋'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入蜂蜜'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用油炸技法'},
            {'source': 'n7', 'target': 'dish', 'relation': '入选', 'desc': '入选满汉全席'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '努尔哈赤命名'},
            {'source': 'dish', 'target': 'n9', 'relation': '传播', 'desc': '入关后传播全国'}
        ]
    },
    {
        'id': 13,
        'name': '漆油茶',
        'ethnic': '傈僳族',
        'region': '云南',
        'description': '漆油茶是云南怒江傈僳族的传统饮品，以漆树籽榨取的漆油和茶叶共同打制而成，是傈僳族待客和日常生活的必备饮品。',
        'nodes': [
            {'id': 'n1', 'name': '傈僳族', 'type': 'ethnic', 'description': '峡谷中的民族', 'detail': '傈僳族主要聚居在云南省怒江傈僳族自治州，世代生活在怒江峡谷之中'},
            {'id': 'n2', 'name': '怒江', 'type': 'region', 'description': '世界自然遗产地', 'detail': '怒江大峡谷是世界上最长的大峡谷之一，傈僳族在此世代繁衍'},
            {'id': 'n3', 'name': '漆树籽', 'type': 'ingredient', 'description': '漆油原料', 'detail': '漆树籽可榨取漆油，是傈僳族独特的食用油，有特殊的香气'},
            {'id': 'n4', 'name': '茶叶', 'type': 'ingredient', 'description': '峡谷生态茶', 'detail': '怒江峡谷的高山茶叶，生长在无污染的生态环境中'},
            {'id': 'n5', 'name': '盐', 'type': 'ingredient', 'description': '调味必备', 'detail': '漆油茶喜咸，加盐后口感更佳，是峡谷居民补充盐分的方式'},
            {'id': 'n6', 'name': '打制技法', 'type': 'technique', 'description': '傈僳族独特制法', 'detail': '将漆油、茶叶、盐放入竹筒中，用木杵反复捣打至乳化'},
            {'id': 'n7', 'name': '峡谷待客', 'type': 'custom', 'description': '傈僳族热情好客', 'detail': '客人进门，傈僳族必打一碗漆油茶，双手捧上表示敬意'},
            {'id': 'n8', 'name': '纹面传说', 'type': 'legend', 'description': '漆油茶与傈僳族', 'detail': '相传古时傈僳族女子以漆油护肤，漆油茶因此成为民族饮品代代相传'},
            {'id': 'n9', 'name': '纹面女文化', 'type': 'history', 'description': '即将消失的文化符号', 'detail': '漆油茶见证了傈僳族独特的纹面文化，如今这一文化正在消失'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '傈僳族传统饮品'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自怒江峡谷'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用漆树籽'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用茶叶'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入盐'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用打制技法'},
            {'source': 'n7', 'target': 'dish', 'relation': '承载', 'desc': '承载待客礼仪'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '与纹面传说相关'},
            {'source': 'dish', 'target': 'n9', 'relation': '见证', 'desc': '见证纹面文化'}
        ]
    },
    {
        'id': 14,
        'name': '侗族腌鱼',
        'ethnic': '侗族',
        'region': '贵州',
        'description': '侗族腌鱼是贵州黔东南侗族的传统美食，将鲤鱼与糯米共同腌制发酵数月，酸味醇厚，是侗族待客的最高礼遇。',
        'nodes': [
            {'id': 'n1', 'name': '侗族', 'type': 'ethnic', 'description': '擅长歌唱的民族', 'detail': '侗族是中国南方少数民族之一，以大歌著称，有"诗的家乡，歌的海洋"之美誉'},
            {'id': 'n2', 'name': '黔东南', 'type': 'region', 'description': '侗族主要聚居地', 'detail': '黔东南苗族侗族自治州是侗族最大的聚居地，生态环境优美'},
            {'id': 'n3', 'name': '鲤鱼', 'type': 'ingredient', 'description': '稻田养殖', 'detail': '黔东南稻田养鱼传统悠久，鲤鱼肉质细嫩，是腌鱼的最佳原料'},
            {'id': 'n4', 'name': '糯米', 'type': 'ingredient', 'description': '腌制引子', 'detail': '糯米是腌鱼的关键配料，吸收鱼汁后发酵成酸甜的糯米酱'},
            {'id': 'n5', 'name': '辣椒', 'type': 'ingredient', 'description': '侗家辛辣', 'detail': '辣椒是侗族饮食的灵魂，腌鱼中加入辣椒增添风味'},
            {'id': 'n6', 'name': '长期发酵', 'type': 'technique', 'description': '侗族独特发酵法', 'detail': '将鱼与糯米饭、辣椒层层叠放，发酵数月以上，时间越长味道越醇'},
            {'id': 'n7', 'name': '侗年', 'type': 'custom', 'description': '侗族最盛大的节日', 'detail': '侗年期间，侗族家家户户杀鱼腌制，腌鱼是待客的最高礼遇'},
            {'id': 'n8', 'name': '萨岁', 'type': 'legend', 'description': '侗族祖母神', 'detail': '相传萨岁是侗族的祖母神，她教会侗家人腌制腌鱼，流传至今'},
            {'id': 'n9', 'name': '稻鱼共生', 'type': 'history', 'description': '千年农耕智慧', 'detail': '侗族腌鱼源于稻鱼共生的农耕文明，体现了侗族人民的生态智慧'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '侗族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自黔东南'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用鲤鱼'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用糯米'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入辣椒'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用长期发酵'},
            {'source': 'n7', 'target': 'dish', 'relation': '必备', 'desc': '侗年必备'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '与萨岁传说相关'},
            {'source': 'dish', 'target': 'n9', 'relation': '传承', 'desc': '传承稻鱼共生智慧'}
        ]
    },
    {
        'id': 15,
        'name': '瑶家腊肉',
        'ethnic': '瑶族',
        'region': '广西',
        'description': '瑶家腊肉是广西恭城瑶族的传统美食，在入冬时节将猪肉腌制后高挂火塘上，用烟火慢慢熏制，肥而不腻，醇香四溢。',
        'nodes': [
            {'id': 'n1', 'name': '瑶族', 'type': 'ethnic', 'description': '过山瑶的民族', 'detail': '瑶族是中国南方少数民族，因刀耕火种、游耕迁移被称为"过山瑶"'},
            {'id': 'n2', 'name': '恭城', 'type': 'region', 'description': '瑶族重要聚居地', 'detail': '广西恭城瑶族自治县是瑶族重要聚居地，保存着丰富的瑶族文化'},
            {'id': 'n3', 'name': '猪肉', 'type': 'ingredient', 'description': '瑶家年猪', 'detail': '瑶族农历年前杀猪，选用自家养的土猪，肉质香浓'},
            {'id': 'n4', 'name': '盐', 'type': 'ingredient', 'description': '腌制基础', 'detail': '粗盐涂抹猪肉，是腊肉制作的第一步，也是防腐的关键'},
            {'id': 'n5', 'name': '糯米酒', 'type': 'ingredient', 'description': '瑶家特产', 'detail': '用糯米酿造的米酒，用于腌制，增添独特酒香'},
            {'id': 'n6', 'name': '烟火熏制', 'type': 'technique', 'description': '瑶族传统技法', 'detail': '将腌制好的猪肉高挂火塘之上，用松木烟火慢慢熏制，月余而成'},
            {'id': 'n7', 'name': '盘王节', 'type': 'custom', 'description': '瑶族祭祀祖先', 'detail': '盘王节是瑶族最盛大的节日，祭祀祖先盘王，腊肉是祭品之一'},
            {'id': 'n8', 'name': '盘王', 'type': 'legend', 'description': '瑶族始祖', 'detail': '相传盘王是瑶族始祖，一日外出打猎时被山羊撞下山崖，人们以羊肉祭奠，后演变以猪肉替代'},
            {'id': 'n9', 'name': '游耕迁徙', 'type': 'history', 'description': '瑶族千年迁徙史', 'detail': '瑶族历史上多次南迁，腊肉便于携带保存，是迁徙路上的重要食物'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '瑶族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自恭城'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用猪肉'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '用盐腌制'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入糯米酒'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用烟火熏制'},
            {'source': 'n7', 'target': 'dish', 'relation': '祭品', 'desc': '盘王节祭品'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '与盘王传说相关'},
            {'source': 'dish', 'target': 'n9', 'relation': '承载', 'desc': '承载迁徙记忆'}
        ]
    },
    {
        'id': 16,
        'name': '乳扇',
        'ethnic': '白族',
        'region': '云南',
        'description': '乳扇是云南大理白族的传统奶制品，以新鲜牛奶点酸浆制而成，薄如蝉翼，可油炸、可生吃，是白族三道茶中的一道美味。',
        'nodes': [
            {'id': 'n1', 'name': '白族', 'type': 'ethnic', 'description': '云南世居民族', 'detail': '白族主要聚居在云南省大理白族自治州，有着自己独特的语言和文化'},
            {'id': 'n2', 'name': '大理', 'type': 'region', 'description': '白族文化中心', 'detail': '大理白族自治州是白族文化的中心，风花雪月，山水如画'},
            {'id': 'n3', 'name': '牛奶', 'type': 'ingredient', 'description': '大理新鲜牛奶', 'detail': '大理洱源地区牛奶品质优良，是制作乳扇的原料'},
            {'id': 'n4', 'name': '酸浆', 'type': 'ingredient', 'description': '天然凝固剂', 'detail': '用制作鹤庆乾酒后剩余的酸浆作为凝固剂，是白族的独特创造'},
            {'id': 'n5', 'name': '涂抹技法', 'type': 'technique', 'description': '白族传统制法', 'detail': '将酸浆涂抹在平底锅上，摊开凝固，形成薄如蝉翼的乳扇'},
            {'id': 'n6', 'name': '三道茶', 'type': 'custom', 'description': '白族待客礼仪', 'detail': '白族三道茶分别是苦茶、甜茶、回味茶，乳扇是甜茶中的配点'},
            {'id': 'n7', 'name': '小锤敲', 'type': 'legend', 'description': '乳扇的传说', 'detail': '相传白族姑娘小锤在梦中得到仙人指点，用酸浆制出了乳扇，从此代代相传'},
            {'id': 'n8', 'name': '南诏大理国', 'type': 'history', 'description': '千年白族文明', 'detail': '乳扇见证了南诏、大理国的千年文明，是白族饮食文化的重要符号'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '白族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自大理'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用牛奶'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用酸浆'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用涂抹技法'},
            {'source': 'n6', 'target': 'dish', 'relation': '搭配', 'desc': '搭配三道茶'},
            {'source': 'dish', 'target': 'n7', 'relation': '源于', 'desc': '源于小锤传说'},
            {'source': 'dish', 'target': 'n8', 'relation': '见证', 'desc': '见证南诏大理历史'}
        ]
    },
    {
        'id': 17,
        'name': '乌米饭',
        'ethnic': '畲族',
        'region': '福建',
        'description': '乌米饭是福建福安畲族的传统美食，以乌饭树叶染色的糯米蒸制而成，乌黑发亮，香软可口，是畲族三月三乌饭节的专属美食。',
        'nodes': [
            {'id': 'n1', 'name': '畲族', 'type': 'ethnic', 'description': '盘瓠后裔', 'detail': '畲族是中国南方少数民族，相传是盘瓠的后代，有着自己独特的民族传说'},
            {'id': 'n2', 'name': '福安', 'type': 'region', 'description': '畲族重要聚居地', 'detail': '福建省福安市是畲族重要聚居地，保存着丰富的畲族文化'},
            {'id': 'n3', 'name': '糯米', 'type': 'ingredient', 'description': '畲家主食', 'detail': '糯米是畲族的主食之一，乌米饭选用上等糯米'},
            {'id': 'n4', 'name': '乌饭树叶', 'type': 'ingredient', 'description': '天然黑色染料', 'detail': '乌饭树叶学名南烛，捣碎取汁浸泡糯米，得天然黑色'},
            {'id': 'n5', 'name': '蒸制技法', 'type': 'technique', 'description': '畲族传统蒸法', 'detail': '将染色糯米沥干后上笼蒸熟，乌黑油亮，软糯香甜'},
            {'id': 'n6', 'name': '三月三乌饭节', 'type': 'custom', 'description': '畲族最重要的节日', 'detail': '每年农历三月初三，畲族举行乌饭节，家家户户做乌米饭祭祖'},
            {'id': 'n7', 'name': '盘瓠', 'type': 'legend', 'description': '畲族始祖神话', 'detail': '相传盘瓠为国立功，畲族祖先以乌米饭祭奠他，传承成俗'},
            {'id': 'n8', 'name': '凤凰迁徙', 'type': 'history', 'description': '畲族千年迁徙', 'detail': '畲族历史上从广东潮州迁徙至福建，乌米饭是迁徙记忆的载体'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '畲族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自福安'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用糯米'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '用乌饭树叶染色'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用蒸制技法'},
            {'source': 'n6', 'target': 'dish', 'relation': '必备', 'desc': '三月三必备'},
            {'source': 'dish', 'target': 'n7', 'relation': '源于', 'desc': '源于盘瓠传说'},
            {'source': 'dish', 'target': 'n8', 'relation': '承载', 'desc': '承载迁徙历史'}
        ]
    },
    {
        'id': 18,
        'name': '血灌肠',
        'ethnic': '土家族',
        'region': '湖北',
        'description': '血灌肠是湖北恩施土家族的传统美食，将新鲜猪血与糯米、豆腐混合后灌入猪肠中蒸制而成，是土家族土家年必不可少的年夜饭。',
        'nodes': [
            {'id': 'n1', 'name': '土家族', 'type': 'ethnic', 'description': '湘鄂西世居民族', 'detail': '土家族是中国西南少数民族之一，主要分布在湖南、湖北、重庆等地'},
            {'id': 'n2', 'name': '恩施', 'type': 'region', 'description': '土家族聚居地', 'detail': '湖北省恩施土家族苗族自治州是土家族重要聚居地'},
            {'id': 'n3', 'name': '猪血', 'type': 'ingredient', 'description': '土家血色美食', 'detail': '新鲜猪血是血灌肠的主要原料，色泽红润，营养丰富'},
            {'id': 'n4', 'name': '糯米', 'type': 'ingredient', 'description': '土家主食', 'detail': '糯米与猪血混合，蒸制后口感软糯，吸收血的鲜香'},
            {'id': 'n5', 'name': '豆腐', 'type': 'ingredient', 'description': '土家石磨豆腐', 'detail': '土家石磨豆腐细嫩可口，与猪血糯米混合增添层次'},
            {'id': 'n6', 'name': '蒸制技法', 'type': 'technique', 'description': '土家族传统技法', 'detail': '将血、糯米、豆腐混合后灌入猪肠，蒸熟切片食用'},
            {'id': 'n7', 'name': '土家年', 'type': 'custom', 'description': '土家族最重要节日', 'detail': '土家族过赶年，比汉族春节早一天，血灌肠是土家年必备'},
            {'id': 'n8', 'name': '土司文化', 'type': 'history', 'description': '千年土司制度', 'detail': '血灌肠见证了恩施土司制度的兴衰，是土家族历史文化的载体'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '土家族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自恩施'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用猪血'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '加入糯米'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入豆腐'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用蒸制技法'},
            {'source': 'n7', 'target': 'dish', 'relation': '必备', 'desc': '土家年必备'},
            {'source': 'dish', 'target': 'n8', 'relation': '见证', 'desc': '见证土司文化'}
        ]
    },
    {
        'id': 19,
        'name': '打糕',
        'ethnic': '朝鲜族',
        'region': '黑龙江',
        'description': '打糕是黑龙江朝鲜族的传统点心，将糯米蒸熟后放在石臼中反复捶打至粘稠，再裹以黄豆粉，香甜软糯，是朝鲜族节日和待客的必备。',
        'nodes': [
            {'id': 'n1', 'name': '朝鲜族', 'type': 'ethnic', 'description': '跨境而居的民族', 'detail': '朝鲜族主要分布在中国东北黑龙江、吉林等地，与朝鲜半岛同源'},
            {'id': 'n2', 'name': '黑龙江', 'type': 'region', 'description': '朝鲜族聚居地', 'detail': '黑龙江省有大量朝鲜族聚居，创造了独特的东北朝鲜族文化'},
            {'id': 'n3', 'name': '糯米', 'type': 'ingredient', 'description': '打糕主料', 'detail': '糯米是打糕的唯一主料，蒸熟后黏性极强'},
            {'id': 'n4', 'name': '黄豆粉', 'type': 'ingredient', 'description': '裹面香料', 'detail': '黄豆炒熟磨粉，裹在打糕表面，增添豆香与甜味'},
            {'id': 'n5', 'name': '白糖', 'type': 'ingredient', 'description': '调味甜品', 'detail': '朝鲜族打糕喜甜，加入白糖使口感更加甜美'},
            {'id': 'n6', 'name': '石臼捶打', 'type': 'technique', 'description': '朝鲜族传统制法', 'detail': '将蒸熟的糯米放在石臼中，用木锤反复捶打至完全起粘'},
            {'id': 'n7', 'name': '回甲节', 'type': 'custom', 'description': '朝鲜族老人60岁生日', 'detail': '回甲节是朝鲜族重要节日，打糕是必备祝寿食品'},
            {'id': 'n8', 'name': '新罗九timestamps', 'type': 'legend', 'description': '打糕的历史传说', 'detail': '相传新罗时代，打糕由宫廷传入民间，成为朝鲜族传统美食'},
            {'id': 'n9', 'name': '朝鲜族迁入东北', 'type': 'history', 'description': '百年迁徒史', 'detail': '19世纪中叶，朝鲜族迁入东北，将打糕文化带到中国'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '朝鲜族传统点心'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自黑龙江'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用糯米'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '裹以黄豆粉'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入白糖'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用石臼捶打'},
            {'source': 'n7', 'target': 'dish', 'relation': '必备', 'desc': '回甲节必备'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '源于新罗传说'},
            {'source': 'dish', 'target': 'n9', 'relation': '传播', 'desc': '迁入东北后传承'}
        ]
    },
    {
        'id': 20,
        'name': '切嘞',
        'ethnic': '羌族',
        'region': '四川',
        'description': '切嘞是四川阿坝羌族的传统美食，将玉米面填入羊肚中煮制而成，是羌族端公祭祀和日常生活中最重要的食物。',
        'nodes': [
            {'id': 'n1', 'name': '羌族', 'type': 'ethnic', 'description': '云朵上的民族', 'detail': '羌族是中国西南古老民族，主要聚居在四川省阿坝藏族羌族自治州'},
            {'id': 'n2', 'name': '阿坝', 'type': 'region', 'description': '羌族主要聚居地', 'detail': '阿坝藏族羌族自治州位于四川西北部，羌族在此世代居住'},
            {'id': 'n3', 'name': '玉米面', 'type': 'ingredient', 'description': '羌家主食', 'detail': '玉米是阿坝地区的主要农作物，羌族将其磨面制作切嘞'},
            {'id': 'n4', 'name': '羊肚', 'type': 'ingredient', 'description': '天然容器', 'detail': '羊肚坚韧耐煮，是包裹玉米面的天然容器，煮后羊肚也成美食'},
            {'id': 'n5', 'name': '盐', 'type': 'ingredient', 'description': '简单调味', 'detail': '切嘞只需加盐调味，保持玉米和羊肚的原香'},
            {'id': 'n6', 'name': '水煮技法', 'type': 'technique', 'description': '羌族传统制法', 'detail': '将玉米面填入羊肚，两端扎紧，放入锅中水煮数小时'},
            {'id': 'n7', 'name': '端公祭祀', 'type': 'custom', 'description': '羌族宗教仪式', 'detail': '羌族端公是沟通天地的祭司，祭祀时切嘞是核心祭品'},
            {'id': 'n8', 'name': '大禹', 'type': 'legend', 'description': '羌族与大禹传说', 'detail': '相传大禹是羌族人，切嘞供奉大禹，象征羌族对祖先的纪念'},
            {'id': 'n9', 'name': '古羌文明', 'type': 'history', 'description': '华夏文明的重要源头', 'detail': '羌族是中华文明的重要源头之一，切嘞承载着古羌文明的饮食记忆'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '羌族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自阿坝'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用玉米面'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用羊肚'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入盐'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用水煮技法'},
            {'source': 'n7', 'target': 'dish', 'relation': '祭品', 'desc': '端公祭祀祭品'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '与大禹传说相关'},
            {'source': 'dish', 'target': 'n9', 'relation': '承载', 'desc': '承载古羌文明'}
        ]
    },
    {
        'id': 21,
        'name': '竹筒茶',
        'ethnic': '布朗族',
        'region': '云南',
        'description': '竹筒茶是云南西双版纳布朗族的传统茶叶，将新鲜茶叶塞入竹筒中捣实，存放发酵后饮用，是布朗族待客和日常的必备饮品。',
        'nodes': [
            {'id': 'n1', 'name': '布朗族', 'type': 'ethnic', 'description': '云南古老民族', 'detail': '布朗族是云南古老的世居民族之一，主要聚居在西双版纳勐海县'},
            {'id': 'n2', 'name': '西双版纳', 'type': 'region', 'description': '热带雨林地区', 'detail': '西双版纳热带雨林气候适宜茶树生长，是普洱茶的重要产区'},
            {'id': 'n3', 'name': '茶叶', 'type': 'ingredient', 'description': '布朗族生态茶', 'detail': '布朗族世代种茶，选用古树茶的一芽二叶为原料'},
            {'id': 'n4', 'name': '香竹', 'type': 'ingredient', 'description': '竹筒原料', 'detail': '选用西双版纳特有的香竹，竹香与茶香相互交融'},
            {'id': 'n5', 'name': '捣实工艺', 'type': 'technique', 'description': '布朗族传统制法', 'detail': '将茶叶塞入竹筒中反复捣实，使茶叶与竹壁紧密结合'},
            {'id': 'n6', 'name': '山康节', 'type': 'custom', 'description': '布朗族祭祀节', 'detail': '山康节是布朗族最盛大的节日，祭祀茶祖，竹筒茶是祭品'},
            {'id': 'n7', 'name': '帕布朗', 'type': 'legend', 'description': '布朗族茶祖', 'detail': '相传布朗族祖先帕布朗是第一个发现和种植茶叶的人，布朗族尊其为茶祖'},
            {'id': 'n8', 'name': '濮人种茶', 'type': 'history', 'description': '布朗族千年茶文化', 'detail': '布朗族是云南最早种茶的民族之一，被誉为"茶始之地"的民族'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '布朗族传统茶饮'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自西双版纳'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用古树茶叶'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用香竹'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用捣实工艺'},
            {'source': 'n6', 'target': 'dish', 'relation': '祭品', 'desc': '山康节祭品'},
            {'source': 'dish', 'target': 'n7', 'relation': '源于', 'desc': '与茶祖帕布朗相关'},
            {'source': 'dish', 'target': 'n8', 'relation': '传承', 'desc': '传承千年茶文化'}
        ]
    },
    {
        'id': 22,
        'name': '酥脆筒',
        'ethnic': '哈尼族',
        'region': '云南',
        'description': '酥脆筒是云南红河哈尼族的传统油炸点心，以糯米和红糖为原料，油炸后外酥内软，香甜可口，是哈尼族节日待客的必备点心。',
        'nodes': [
            {'id': 'n1', 'name': '哈尼族', 'type': 'ethnic', 'description': '梯田农耕民族', 'detail': '哈尼族是云南红河地区的世居民族，以种植梯田水稻著称'},
            {'id': 'n2', 'name': '红河', 'type': 'region', 'description': '哈尼族主要聚居地', 'detail': '红河哈尼族彝族自治州是哈尼族最大的聚居地'},
            {'id': 'n3', 'name': '糯米', 'type': 'ingredient', 'description': '哈尼族主食', 'detail': '梯田糯米是哈尼族的主食，用于制作各种点心'},
            {'id': 'n4', 'name': '红糖', 'type': 'ingredient', 'description': '哈尼族甘蔗糖', 'detail': '红河地区甘蔗丰富，哈尼族用甘蔗熬制红糖'},
            {'id': 'n5', 'name': '油炸技法', 'type': 'technique', 'description': '哈尼族传统技法', 'detail': '将糯米面包裹红糖，切条油炸至金黄酥脆'},
            {'id': 'n6', 'name': '昂玛节', 'type': 'custom', 'description': '哈尼族祭寨神', 'detail': '昂玛节是哈尼族最重要的祭祀节日，酥脆筒是祭祀和待客必备'},
            {'id': 'n7', 'name': '哈尼四季', 'type': 'legend', 'description': '酥脆筒与农耕', 'detail': '哈尼族有句谚语"春种秋收，酥脆筒里说丰收"，酥脆筒象征五谷丰登'},
            {'id': 'n8', 'name': '梯田文明', 'type': 'history', 'description': '哈尼族千年梯田', 'detail': '酥脆筒承载着哈尼族梯田农耕文明的智慧，是丰收的象征'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '哈尼族传统点心'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自红河'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用糯米'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '加入红糖'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用油炸技法'},
            {'source': 'n6', 'target': 'dish', 'relation': '必备', 'desc': '昂玛节必备'},
            {'source': 'dish', 'target': 'n7', 'relation': '象征', 'desc': '象征丰收'},
            {'source': 'dish', 'target': 'n8', 'relation': '传承', 'desc': '传承梯田文明'}
        ]
    },
    {
        'id': 23,
        'name': '酒糕',
        'ethnic': '纳西族',
        'region': '云南',
        'description': '酒糕是云南丽江纳西族的传统点心，以糯米和白酒为原料，蒸制而成，甜中带酒香，是纳西族三叠水和节庆待客的常见点心。',
        'nodes': [
            {'id': 'n1', 'name': '纳西族', 'type': 'ethnic', 'description': '东巴文化民族', 'detail': '纳西族主要聚居在云南省丽江纳西族自治县，创造了独特的东巴文化'},
            {'id': 'n2', 'name': '丽江', 'type': 'region', 'description': '纳西族文化中心', 'detail': '丽江是世界文化遗产，纳西族在此世代居住，创造灿烂文明'},
            {'id': 'n3', 'name': '糯米', 'type': 'ingredient', 'description': '纳西族主食', 'detail': '丽江糯米品质优良，是纳西族传统点心和酿酒的主要原料'},
            {'id': 'n4', 'name': '甜酒曲', 'type': 'ingredient', 'description': '纳西族酒曲', 'detail': '用纳西族传统方法制作的甜酒曲，是酒糕发酵的关键'},
            {'id': 'n5', 'name': '蒸制技法', 'type': 'technique', 'description': '纳西族传统制法', 'detail': '糯米蒸熟后拌入酒曲，发酵后再次蒸制，形成独特的酒香'},
            {'id': 'n6', 'name': '三叠水', 'type': 'custom', 'description': '纳西族待客礼仪', 'detail': '三叠水是纳西族最高规格的待客宴席，酒糕是其中一道甜点'},
            {'id': 'n7', 'name': '东巴经', 'type': 'legend', 'description': '酒糕与东巴文化', 'detail': '相传东巴经中有记载，酒糕是纳西族祭祀天地时供奉的圣品'},
            {'id': 'n8', 'name': '茶马古道', 'type': 'history', 'description': '纳西族的商贸历史', 'detail': '酒糕见证了茶马古道上纳西族的商贸活动，是古道文化的一部分'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '纳西族传统点心'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自丽江'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用糯米'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '使用甜酒曲'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用蒸制技法'},
            {'source': 'n6', 'target': 'dish', 'relation': '入选', 'desc': '入选三叠水'},
            {'source': 'dish', 'target': 'n7', 'relation': '源于', 'desc': '与东巴经相关'},
            {'source': 'dish', 'target': 'n8', 'relation': '见证', 'desc': '见证茶马古道'}
        ]
    },
    {
        'id': 24,
        'name': '凉拌菜',
        'ethnic': '傣族',
        'region': '云南',
        'description': '柠檬凉拌菜是云南德宏傣族的经典开胃菜，以新鲜蔬菜配以柠檬、鱼露、小米辣等调料凉拌而成，酸辣开胃，是傣族日常餐桌上不可或缺的菜肴。',
        'nodes': [
            {'id': 'n1', 'name': '傣族', 'type': 'ethnic', 'description': '水边民族', 'detail': '傣族主要聚居在云南省德宏傣族景颇族自治州，傍水而居'},
            {'id': 'n2', 'name': '德宏', 'type': 'region', 'description': '傣族主要聚居地', 'detail': '德宏州位于云南西部边境，气候湿热，适合种植蔬菜和热带水果'},
            {'id': 'n3', 'name': '新鲜蔬菜', 'type': 'ingredient', 'description': '德宏生态蔬菜', 'detail': '德宏气候温暖，蔬菜种类繁多，常用豆角、苦瓜、莴笋等'},
            {'id': 'n4', 'name': '柠檬', 'type': 'ingredient', 'description': '傣族酸味灵魂', 'detail': '柠檬是傣族凉拌菜的主要酸味来源，清新爽口'},
            {'id': 'n5', 'name': '鱼露', 'type': 'ingredient', 'description': '德宏特产', 'detail': '用德宏本地鱼虾发酵酿制的鱼露，是傣族凉拌菜独有的鲜味'},
            {'id': 'n6', 'name': '凉拌技法', 'type': 'technique', 'description': '傣族独特烹饪法', 'detail': '将蔬菜焯水或生吃，加入柠檬汁、鱼露、小米辣拌匀'},
            {'id': 'n7', 'name': '泼水节', 'type': 'custom', 'description': '傣族最盛大节日', 'detail': '傣族泼水节期间，凉拌菜是节日餐桌上必不可少的开胃菜'},
            {'id': 'n8', 'name': '孔雀舞', 'type': 'legend', 'description': '凉拌菜与傣族艺术', 'detail': '相传孔雀公主与傣族王子相恋，凉拌菜是他们的定情之物'},
            {'id': 'n9', 'name': '贝叶文化', 'type': 'history', 'description': '傣族的文字文明', 'detail': '凉拌菜承载着傣族贝叶文化的记忆，是傣族饮食文明的重要组成部分'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '傣族经典开胃菜'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自德宏'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用新鲜蔬菜'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '加入柠檬'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入鱼露'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用凉拌技法'},
            {'source': 'n7', 'target': 'dish', 'relation': '必备', 'desc': '泼水节必备'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '与孔雀公主传说相关'},
            {'source': 'dish', 'target': 'n9', 'relation': '传承', 'desc': '传承贝叶文化'}
        ]
    },
    {
        'id': 25,
        'name': '酥油牛肉',
        'ethnic': '普米族',
        'region': '云南',
        'description': '酥油牛肉是云南怒江普米族的传统美食，将牦牛肉与酥油共同炖煮，肉烂汤浓，是普米族待客和日常的高营养食物。',
        'nodes': [
            {'id': 'n1', 'name': '普米族', 'type': 'ethnic', 'description': '云岭山民', 'detail': '普米族主要聚居在云南省怒江傈僳族自治州，是云岭山脉的世居民族'},
            {'id': 'n2', 'name': '怒江', 'type': 'region', 'description': '普米族聚居地', 'detail': '怒江峡谷地形险峻，普米族世代在此农耕与放牧'},
            {'id': 'n3', 'name': '牦牛肉', 'type': 'ingredient', 'description': '高原特产', 'detail': '普米族生活在高寒山区，牦牛是重要的蛋白质来源'},
            {'id': 'n4', 'name': '酥油', 'type': 'ingredient', 'description': '普米族日常油脂', 'detail': '酥油是普米族日常烹饪的主要油脂，营养丰富'},
            {'id': 'n5', 'name': '高原炖煮', 'type': 'technique', 'description': '普米族传统技法', 'detail': '牦牛肉与酥油共同炖煮数小时，肉质酥烂，汤汁浓郁'},
            {'id': 'n6', 'name': '吾昔节', 'type': 'custom', 'description': '普米族新年', 'detail': '吾昔节是普米族最重要的节日，酥油牛肉是节日盛宴的主菜'},
            {'id': 'n7', 'name': '韩归', 'type': 'legend', 'description': '普米族创世神话', 'detail': '相传普米族的祖先韩归从天而降，教会普米人饲养牦牛、制作酥油'},
            {'id': 'n8', 'name': '氐羌迁徙', 'type': 'history', 'description': '普米族的历史起源', 'detail': '普米族源于古代氐羌族群，历史上经历了漫长的迁徙历程'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '普米族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自怒江峡谷'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用牦牛肉'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '加入酥油'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用高原炖煮'},
            {'source': 'n6', 'target': 'dish', 'relation': '主菜', 'desc': '吾昔节主菜'},
            {'source': 'dish', 'target': 'n7', 'relation': '源于', 'desc': '与韩归传说相关'},
            {'source': 'dish', 'target': 'n8', 'relation': '承载', 'desc': '承载氐羌迁徙史'}
        ]
    },
    {
        'id': 26,
        'name': '炒青稞',
        'ethnic': '门巴族',
        'region': '西藏',
        'description': '炒青稞是西藏墨脱门巴族的传统主食，将青稞炒熟后磨成糌粑，是门巴族日常生活中不可或缺的能量来源。',
        'nodes': [
            {'id': 'n1', 'name': '门巴族', 'type': 'ethnic', 'description': '西藏东南部民族', 'detail': '门巴族主要分布在西藏自治区东南部的墨脱县和错那县'},
            {'id': 'n2', 'name': '墨脱', 'type': 'region', 'description': '莲花圣地', 'detail': '墨脱县位于雅鲁藏布江大峡谷，是中国最后一个通公路的县'},
            {'id': 'n3', 'name': '青稞', 'type': 'ingredient', 'description': '高原主食', 'detail': '青稞是藏族地区最主要的粮食作物，耐寒耐旱，营养丰富'},
            {'id': 'n4', 'name': '盐', 'type': 'ingredient', 'description': '简单调味', 'detail': '门巴族炒青稞只需加少许盐，保持青稞的原香'},
            {'id': 'n5', 'name': '炒制技法', 'type': 'technique', 'description': '门巴族传统制法', 'detail': '将青稞洗净晒干后，用砂锅或铁锅炒熟，再磨成粉'},
            {'id': 'n6', 'name': '日常饮食', 'type': 'custom', 'description': '门巴族生活习惯', 'detail': '门巴族每日三餐以炒青稞糌粑为主，配以酥油茶或辣椒'},
            {'id': 'n7', 'name': '喜马拉雅', 'type': 'legend', 'description': '炒青稞与高原', 'detail': '相传门巴族的祖先在喜马拉雅山区发现了青稞，从此代代相传'},
            {'id': 'n8', 'name': '藏彝走廊', 'type': 'history', 'description': '门巴族的历史迁徙', 'detail': '门巴族历史上从东部地区迁徙至西藏，是藏彝走廊文化的重要组成部分'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '门巴族传统主食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自墨脱'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用青稞'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '加入盐'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用炒制技法'},
            {'source': 'n6', 'target': 'dish', 'relation': '主食', 'desc': '日常主食'},
            {'source': 'dish', 'target': 'n7', 'relation': '源于', 'desc': '与喜马拉雅相关'},
            {'source': 'dish', 'target': 'n8', 'relation': '传承', 'desc': '传承藏彝走廊文化'}
        ]
    },
    {
        'id': 27,
        'name': '沙子面',
        'ethnic': '裕固族',
        'region': '甘肃',
        'description': '沙子面是甘肃张掖裕固族的传统面食，因和面时加入烫面的"沙子"而得名，面条细如丝，是裕固族待客和节庆的必备主食。',
        'nodes': [
            {'id': 'n1', 'name': '裕固族', 'type': 'ethnic', 'description': '甘肃特有民族', 'detail': '裕固族是甘肃省特有的少数民族，主要聚居在张掖市肃南裕固族自治县'},
            {'id': 'n2', 'name': '肃南', 'type': 'region', 'description': '裕固族聚居地', 'detail': '肃南裕固族自治县位于甘肃河西走廊中部，是裕固族的聚居地'},
            {'id': 'n3', 'name': '面粉', 'type': 'ingredient', 'description': '裕固族主食', 'detail': '河西走廊小麦品质优良，是裕固族制作面食的主要原料'},
            {'id': 'n4', 'name': '烫面', 'type': 'ingredient', 'description': '沙子面关键', 'detail': '用开水烫面形成的"沙子"状面团，是沙子面名称的由来'},
            {'id': 'n5', 'name': '手工拉制', 'type': 'technique', 'description': '裕固族传统制法', 'detail': '面团反复揉拉，拉成细如丝的面条，技术要求极高'},
            {'id': 'n6', 'name': '婚礼仪式', 'type': 'custom', 'description': '裕固族婚俗', 'detail': '裕固族婚礼上，新娘要亲手做沙子面给新郎吃，象征婚姻长久'},
            {'id': 'n7', 'name': '裕固史诗', 'type': 'legend', 'description': '沙子面的传说', 'detail': '相传裕固族英雄使用沙子面的技艺战胜了敌人，从此沙子面成为民族象征'},
            {'id': 'n8', 'name': '河西走廊', 'type': 'history', 'description': '丝绸之路要道', 'detail': '裕固族是丝绸之路上的重要民族，沙子面见证了东西方饮食文化的交流'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '裕固族传统面食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自肃南'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用面粉'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '加入烫面'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用手工拉制'},
            {'source': 'n6', 'target': 'dish', 'relation': '象征', 'desc': '婚礼象征'},
            {'source': 'dish', 'target': 'n7', 'relation': '源于', 'desc': '与裕固史诗相关'},
            {'source': 'dish', 'target': 'n8', 'relation': '见证', 'desc': '见证丝绸之路'}
        ]
    },
    {
        'id': 28,
        'name': '麦饼',
        'ethnic': '撒拉族',
        'region': '青海',
        'description': '麦饼是青海循化撒拉族的传统面食，将面粉烙制成薄饼，配以肉菜食用，是撒拉族日常主食和待客的必备食品。',
        'nodes': [
            {'id': 'n1', 'name': '撒拉族', 'type': 'ethnic', 'description': '中国特有的少数民族', 'detail': '撒拉族是中国特有的少数民族，主要聚居在青海省循化撒拉族自治县'},
            {'id': 'n2', 'name': '循化', 'type': 'region', 'description': '撒拉族聚居地', 'detail': '循化撒拉族自治县位于青海省东部，黄河流经此地'},
            {'id': 'n3', 'name': '面粉', 'type': 'ingredient', 'description': '黄河沿岸小麦', 'detail': '循化地区黄河沿岸适宜种植小麦，面粉品质优良'},
            {'id': 'n4', 'name': '羊肉', 'type': 'ingredient', 'description': '撒拉族主要肉食', 'detail': '撒拉族以羊肉为重要肉食，与麦饼搭配最为常见'},
            {'id': 'n5', 'name': '烙制技法', 'type': 'technique', 'description': '撒拉族传统制法', 'detail': '将面团擀薄后，放在铁锅上烙制，烙至两面金黄'},
            {'id': 'n6', 'name': '古尔邦节', 'type': 'custom', 'description': '撒拉族重要节日', 'detail': '古尔邦节期间，撒拉族家家户户制作麦饼庆祝节日'},
            {'id': 'n7', 'name': '骆驼泉', 'type': 'legend', 'description': '撒拉族起源传说', 'detail': '相传撒拉族祖先从撒马尔罕东迁，因骆驼喜欢此地泉水而定居'},
            {'id': 'n8', 'name': '丝路贸易', 'type': 'history', 'description': '撒拉族的商贸传统', 'detail': '撒拉族先民曾是丝路商人，麦饼见证了丝绸之路的贸易历史'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '撒拉族传统面食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自循化'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用面粉'},
            {'source': 'dish', 'target': 'n4', 'relation': '搭配', 'desc': '搭配羊肉'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用烙制技法'},
            {'source': 'n6', 'target': 'dish', 'relation': '必备', 'desc': '古尔邦节必备'},
            {'source': 'dish', 'target': 'n7', 'relation': '源于', 'desc': '与骆驼泉传说相关'},
            {'source': 'dish', 'target': 'n8', 'relation': '见证', 'desc': '见证丝路贸易'}
        ]
    },
    {
        'id': 29,
        'name': '手把肉',
        'ethnic': '达斡尔族',
        'region': '内蒙古',
        'description': '手把肉是内蒙古呼伦贝尔达斡尔族的传统美食，将新鲜羊肉白水煮熟后手把着吃，是达斡尔族猎民和农民日常的美味。',
        'nodes': [
            {'id': 'n1', 'name': '达斡尔族', 'type': 'ethnic', 'description': '契丹后裔', 'detail': '达斡尔族是中国北方少数民族，相传是契丹族的后裔'},
            {'id': 'n2', 'name': '呼伦贝尔', 'type': 'region', 'description': '达斡尔族聚居地', 'detail': '呼伦贝尔大草原是达斡尔族的主要聚居地，水草丰美'},
            {'id': 'n3', 'name': '羊肉', 'type': 'ingredient', 'description': '草原放养羊', 'detail': '呼伦贝尔羊肉品质优良，肉质鲜嫩，无膻味'},
            {'id': 'n4', 'name': '野葱', 'type': 'ingredient', 'description': '草原野生香料', 'detail': '达斡尔族烹饪时喜欢加入草原野葱，增添风味'},
            {'id': 'n5', 'name': '白煮技法', 'type': 'technique', 'description': '达斡尔族传统技法', 'detail': '清水白煮，不加任何调味，保留羊肉最原始的鲜美'},
            {'id': 'n6', 'name': '狩猎文化', 'type': 'custom', 'description': '达斡尔族传统生活方式', 'detail': '达斡尔族有悠久的狩猎传统，手把肉是猎人出猎前后的必备'},
            {'id': 'n7', 'name': '契丹起源', 'type': 'legend', 'description': '达斡尔族与契丹', 'detail': '相传达斡尔族是契丹军队的后裔，保留了契丹人吃手把肉的传统'},
            {'id': 'n8', 'name': '索尔霍列', 'type': 'history', 'description': '达斡尔族的历史变迁', 'detail': '达斡尔族历史上经历了多次迁徙，从东北边疆迁至呼伦贝尔'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '达斡尔族传统美食'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自呼伦贝尔'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用草原羊肉'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '加入野葱'},
            {'source': 'dish', 'target': 'n5', 'relation': '采用', 'desc': '采用白煮技法'},
            {'source': 'n6', 'target': 'dish', 'relation': '必备', 'desc': '狩猎必备'},
            {'source': 'dish', 'target': 'n7', 'relation': '源于', 'desc': '与契丹起源相关'},
            {'source': 'dish', 'target': 'n8', 'relation': '传承', 'desc': '传承狩猎文化'}
        ]
    },
    {
        'id': 30,
        'name': '奶茶',
        'ethnic': '蒙古族',
        'region': '新疆',
        'description': '奶茶是新疆博尔塔拉蒙古族的传统饮品，以砖茶和牛奶共同熬制而成，咸香可口，是蒙古族牧民每日必备的饮品，与馕饼搭配最为常见。',
        'nodes': [
            {'id': 'n1', 'name': '蒙古族', 'type': 'ethnic', 'description': '马背上的民族', 'detail': '蒙古族是新疆的重要少数民族之一，主要聚居在博尔塔拉蒙古自治州'},
            {'id': 'n2', 'name': '博尔塔拉', 'type': 'region', 'description': '蒙古族聚居地', 'detail': '博尔塔拉蒙古自治州位于新疆西北部，草原辽阔，是蒙古族牧民的生活区域'},
            {'id': 'n3', 'name': '砖茶', 'type': 'ingredient', 'description': '新疆砖茶', 'detail': '砖茶是新疆蒙古族熬制奶茶的主要茶叶，耐煮味浓'},
            {'id': 'n4', 'name': '牛奶', 'type': 'ingredient', 'description': '草原新鲜牛奶', 'detail': '博尔塔拉草原牛奶品质优良，奶香浓郁'},
            {'id': 'n5', 'name': '盐', 'type': 'ingredient', 'description': '新疆蒙古族喜咸', 'detail': '新疆蒙古族奶茶喜咸，加盐后口感更佳，是草原牧民补充盐分的方式'},
            {'id': 'n6', 'name': '熬制技法', 'type': 'technique', 'description': '蒙古族传统制法', 'detail': '先将砖茶熬出茶色，再加入牛奶和盐共同熬煮至沸腾'},
            {'id': 'n7', 'name': '那达慕', 'type': 'custom', 'description': '蒙古族传统节日', 'detail': '那达慕大会期间，蒙古族会熬制大量奶茶招待八方来客'},
            {'id': 'n8', 'name': '马背文化', 'type': 'legend', 'description': '奶茶与游牧', 'detail': '相传古代蒙古骑兵征战时，奶茶是士兵们补充体力的重要饮品'},
            {'id': 'n9', 'name': '漠西蒙古', 'type': 'history', 'description': '新疆蒙古族的历史', 'detail': '新疆蒙古族源于漠西蒙古部族，奶茶见证了蒙古族在西域的千年历史'}
        ],
        'links': [
            {'source': 'dish', 'target': 'n1', 'relation': '属于', 'desc': '蒙古族传统饮品'},
            {'source': 'dish', 'target': 'n2', 'relation': '产自', 'desc': '产自博尔塔拉'},
            {'source': 'dish', 'target': 'n3', 'relation': '使用', 'desc': '使用砖茶'},
            {'source': 'dish', 'target': 'n4', 'relation': '使用', 'desc': '加入牛奶'},
            {'source': 'dish', 'target': 'n5', 'relation': '使用', 'desc': '加入盐'},
            {'source': 'dish', 'target': 'n6', 'relation': '采用', 'desc': '采用熬制技法'},
            {'source': 'n7', 'target': 'dish', 'relation': '必备', 'desc': '那达慕必备'},
            {'source': 'dish', 'target': 'n8', 'relation': '源于', 'desc': '与马背文化相关'},
            {'source': 'dish', 'target': 'n9', 'relation': '见证', 'desc': '见证漠西蒙古历史'}
        ]
    }
]


def get_echarts_graph(request, dish_id=1):
    """获取ECharts格式的知识图谱数据"""
    graph_data = {
        'nodes': [],
        'links': [],
        'categories': [
            {'name': '美食', 'itemStyle': {'color': '#c94a3a'}},
            {'name': '民族', 'itemStyle': {'color': '#e6c45a'}},
            {'name': '地域', 'itemStyle': {'color': '#3d8c6a'}},
            {'name': '食材', 'itemStyle': {'color': '#7cb342'}},
            {'name': '技法', 'itemStyle': {'color': '#ff7043'}},
            {'name': '习俗', 'itemStyle': {'color': '#ab47bc'}},
            {'name': '传说', 'itemStyle': {'color': '#ffca28'}},
            {'name': '历史渊源', 'itemStyle': {'color': '#5c6bc0'}}
        ]
    }

    type_map = {'ethnic': 1, 'region': 2, 'ingredient': 3, 'technique': 4, 'custom': 5, 'legend': 6, 'history': 7}
    type_color_map = {
        'ethnic': '#e6c45a',
        'region': '#3d8c6a',
        'ingredient': '#7cb342',
        'technique': '#ff7043',
        'custom': '#ab47bc',
        'legend': '#ffca28',
        'history': '#5c6bc0'
    }

    if dish_id == 1:
        dish_data = KNOWLEDGE_GRAPH
    elif dish_id <= len(MORE_DISHES) + 1:
        dish_data = MORE_DISHES[dish_id - 2]
    else:
        dish_data = KNOWLEDGE_GRAPH

    if 'dish' in dish_data:
        dish_info = dish_data['dish']
    else:
        dish_info = dish_data

    graph_data['nodes'].append({
        'id': 'dish',
        'name': dish_info['name'],
        'category': 0,
        'symbolSize': 100,
        'value': dish_info['name'],
        'description': dish_info['description'],
        'ethnic': dish_info['ethnic'],
        'region': dish_info['region'],
        'itemStyle': {'color': '#c94a3a'}
    })

    for node in dish_data['nodes']:
        graph_data['nodes'].append({
            'id': node['id'],
            'name': node['name'],
            'category': type_map.get(node['type'], 0),
            'symbolSize': 60,
            'value': node['name'],
            'description': node['description'],
            'detail': node.get('detail', ''),
            'nodeType': node['type'],
            'itemStyle': {'color': type_color_map.get(node['type'], '#999')}
        })

    # 添加连线
    for link in dish_data['links']:
        graph_data['links'].append({
            'source': link['source'],
            'target': link['target'],
            'name': link['relation'],
            'description': link['desc'],
            'lineStyle': {'color': '#d4af37', 'width': 2}
        })

    return JsonResponse({'code': 200, 'data': graph_data})


def get_all_dishes(request):
    """获取所有非遗美食列表"""
    dishes = [
        {'id': 1, 'name': '酸菜鱼', 'ethnic': '川菜', 'region': '四川'},
        {'id': 2, 'name': '手抓饭', 'ethnic': '维吾尔族', 'region': '新疆'},
        {'id': 3, 'name': '竹筒饭', 'ethnic': '傣族', 'region': '云南'},
        {'id': 4, 'name': '手把肉', 'ethnic': '蒙古族', 'region': '内蒙古'},
        {'id': 5, 'name': '酥油茶', 'ethnic': '藏族', 'region': '西藏'},
        {'id': 6, 'name': '酸汤鱼', 'ethnic': '苗族', 'region': '贵州'},
        {'id': 7, 'name': '清真八大碗', 'ethnic': '回族', 'region': '宁夏'},
        {'id': 8, 'name': '泡菜', 'ethnic': '朝鲜族', 'region': '吉林'},
        {'id': 9, 'name': '马肠', 'ethnic': '哈萨克族', 'region': '新疆'},
        {'id': 10, 'name': '坨坨肉', 'ethnic': '彝族', 'region': '四川'},
        {'id': 11, 'name': '五色糯米饭', 'ethnic': '壮族', 'region': '广西'},
        {'id': 12, 'name': '萨其马', 'ethnic': '满族', 'region': '辽宁'},
        {'id': 13, 'name': '漆油茶', 'ethnic': '傈僳族', 'region': '云南'},
        {'id': 14, 'name': '侗族腌鱼', 'ethnic': '侗族', 'region': '贵州'},
        {'id': 15, 'name': '瑶家腊肉', 'ethnic': '瑶族', 'region': '广西'},
        {'id': 16, 'name': '乳扇', 'ethnic': '白族', 'region': '云南'},
        {'id': 17, 'name': '乌米饭', 'ethnic': '畲族', 'region': '福建'},
        {'id': 18, 'name': '血灌肠', 'ethnic': '土家族', 'region': '湖北'},
        {'id': 19, 'name': '打糕', 'ethnic': '朝鲜族', 'region': '黑龙江'},
        {'id': 20, 'name': '切嘞', 'ethnic': '羌族', 'region': '四川'},
        {'id': 21, 'name': '竹筒茶', 'ethnic': '布朗族', 'region': '云南'},
        {'id': 22, 'name': '酥脆筒', 'ethnic': '哈尼族', 'region': '云南'},
        {'id': 23, 'name': '酒糕', 'ethnic': '纳西族', 'region': '云南'},
        {'id': 24, 'name': '凉拌菜', 'ethnic': '傣族', 'region': '云南'},
        {'id': 25, 'name': '酥油牛肉', 'ethnic': '普米族', 'region': '云南'},
        {'id': 26, 'name': '炒青稞', 'ethnic': '门巴族', 'region': '西藏'},
        {'id': 27, 'name': '沙子面', 'ethnic': '裕固族', 'region': '甘肃'},
        {'id': 28, 'name': '麦饼', 'ethnic': '撒拉族', 'region': '青海'},
        {'id': 29, 'name': '手把肉', 'ethnic': '达斡尔族', 'region': '内蒙古'},
        {'id': 30, 'name': '奶茶', 'ethnic': '蒙古族', 'region': '新疆'},
    ]
    return JsonResponse({'code': 200, 'data': dishes})
