const ethnicData = [
  {
    name: '蒙古族',
    color: '#e74c3c',
    mainFood: '手把肉、奶茶',
    province: '内蒙古',
    cities: ['呼和浩特市', '呼伦贝尔市', '锡林郭勒盟'],
  },
  {
    name: '藏族',
    color: '#9b59b6',
    mainFood: '酥油茶、糌粑',
    province: '西藏',
    cities: ['拉萨市', '日喀则市', '昌都市'],
  },
  {
    name: '维吾尔族',
    color: '#3498db',
    mainFood: '手抓饭、烤包子',
    province: '新疆',
    cities: ['乌鲁木齐市', '喀什市', '伊宁市'],
  },
  {
    name: '苗族',
    color: '#1abc9c',
    mainFood: '酸汤鱼',
    province: '贵州',
    cities: ['贵阳市', '黔东南州', '黔南州'],
  },
  {
    name: '壮族',
    color: '#f39c12',
    mainFood: '五色糯米饭',
    province: '广西',
    cities: ['南宁市', '桂林市', '百色市'],
  },
  {
    name: '回族',
    color: '#27ae60',
    mainFood: '清真八大碗',
    province: '宁夏',
    cities: ['银川市', '吴忠市', '固原市'],
  },
  {
    name: '彝族',
    color: '#e67e22',
    mainFood: '坨坨肉、酸菜汤',
    province: '四川',
    cities: ['凉山州', '楚雄州', '红河州'],
  },
  {
    name: '满族',
    color: '#d35400',
    mainFood: '萨其玛、酸菜白肉',
    province: '辽宁',
    cities: ['沈阳市', '抚顺市', '锦州市'],
  },
  {
    name: '瑶族',
    color: '#8e44ad',
    mainFood: '竹筒饭、油茶',
    province: '广西',
    cities: ['桂林市', '贺州市', '河池市'],
  },
  {
    name: '傣族',
    color: '#2ecc71',
    mainFood: '菠萝饭、香茅草烤鸡',
    province: '云南',
    cities: ['西双版纳', '德宏州', '普洱市'],
  },
  {
    name: '黎族',
    color: '#e91e63',
    mainFood: '竹筒饭、山兰酒',
    province: '海南',
    cities: ['海口市', '三亚市', '五指山市'],
  },
  {
    name: '朝鲜族',
    color: '#00bcd4',
    mainFood: '泡菜、打糕',
    province: '吉林',
    cities: ['延吉市', '图们市', '珲春市'],
  },
  {
    name: '哈萨克族',
    color: '#ff5722',
    mainFood: '马肠、手抓肉',
    province: '新疆',
    cities: ['阿勒泰市', '伊宁市', '哈密市'],
  },
  {
    name: '傈僳族',
    color: '#795548',
    mainFood: '漆油茶、籼米粑',
    province: '云南',
    cities: ['怒江州', '丽江市', '迪庆州'],
  },
  {
    name: '东乡族',
    color: '#607d8b',
    mainFood: '栈羊肉、地锅锅',
    province: '甘肃',
    cities: ['东乡族自治县', '临夏市'],
  },
  {
    name: '佤族',
    color: '#9c27b0',
    mainFood: '水酒、鸡肉烂饭',
    province: '云南',
    cities: ['沧源县', '西盟县', '临沧市'],
  },
  {
    name: '畲族',
    color: '#673ab7',
    mainFood: '乌米饭、糍粑',
    province: '福建',
    cities: ['福州市', '宁德市', '罗源县'],
  },
  {
    name: '高山族',
    color: '#3f51b5',
    mainFood: '石板烤肉、小米麻糬',
    province: '台湾',
    cities: ['台北市', '高雄市', '台东县'],
  },
  {
    name: '拉祜族',
    color: '#009688',
    mainFood: '烤茶、稀饭',
    province: '云南',
    cities: ['澜沧县', '孟连县', '西盟县'],
  },
  {
    name: '水族',
    color: '#00bcd4',
    mainFood: '鱼包韭菜、酸汤',
    province: '贵州',
    cities: ['三都县', '荔波县', '独山县'],
  },
  {
    name: '纳西族',
    color: '#ff9800',
    mainFood: '丽江粑粑、腊排骨',
    province: '云南',
    cities: ['丽江市', '迪庆州', '盐边县'],
  },
  {
    name: '景颇族',
    color: '#cddc39',
    mainFood: '鬼鸡、舂菜',
    province: '云南',
    cities: ['芒市', '瑞丽市', '陇川县'],
  },
  {
    name: '柯尔克孜族',
    color: '#9e9e9e',
    mainFood: '手抓饭、烤肉',
    province: '新疆',
    cities: ['阿图什市', '阿合奇县', '乌恰县'],
  },
  {
    name: '土族',
    color: '#ffeb3b',
    mainFood: '沓沓馍、酿皮',
    province: '青海',
    cities: ['互助县', '大通县', '民和县'],
  },
  {
    name: '达斡尔族',
    color: '#8bc34a',
    mainFood: '手把肉、奶茶',
    province: '内蒙古',
    cities: ['莫力达瓦旗', '阿荣旗', '扎兰屯市'],
  },
  {
    name: '仫佬族',
    color: '#03a9f4',
    mainFood: '重阳酒、豆腐圆',
    province: '广西',
    cities: ['罗城县', '宜州市', '柳州市'],
  },
  {
    name: '羌族',
    color: '#f44336',
    mainFood: '洋芋糍粑、杂酒',
    province: '四川',
    cities: ['茂县', '汶川县', '理县'],
  },
  {
    name: '布朗族',
    color: '#ffc107',
    mainFood: '酸茶、竹筒饭',
    province: '云南',
    cities: ['勐海县', '景洪市', '双江县'],
  },
  {
    name: '毛南族',
    color: '#9c27b0',
    mainFood: '酸肉、米饼',
    province: '广西',
    cities: ['环江县', '南丹县', '河池市'],
  },
  {
    name: '撒拉族',
    color: '#4caf50',
    mainFood: '手抓饭、羊肉串',
    province: '青海',
    cities: ['循化县', '化隆县', '西宁市'],
  },
  {
    name: '塔吉克族',
    color: '#2196f3',
    mainFood: '手抓饭、奶制品',
    province: '新疆',
    cities: ['塔什库尔干县', '喀什市', '莎车县'],
  },
  {
    name: '阿昌族',
    color: '#ff5722',
    mainFood: '酸茶、大薄片',
    province: '云南',
    cities: ['陇川县', '梁河县', '潞西市'],
  },
  {
    name: '普米族',
    color: '#607d8b',
    mainFood: '猪头肉、腌酸肉',
    province: '云南',
    cities: ['兰坪县', '宁蒗县', '丽江县'],
  },
  {
    name: '怒族',
    color: '#d32f2f',
    mainFood: '侠辣、咕嘟酒',
    province: '云南',
    cities: ['福贡县', '贡山县', '兰坪县'],
  },
  {
    name: '京族',
    color: '#1976d2',
    mainFood: '鱼露、风吹饼',
    province: '广西',
    cities: ['东兴市', '防城港市', '钦州市'],
  },
  {
    name: '基诺族',
    color: '#388e3c',
    mainFood: '酸笋、炒山薯',
    province: '云南',
    cities: ['景洪市', '勐腊县', '勐海县'],
  },
  {
    name: '德昂族',
    color: '#7b1fa2',
    mainFood: '酸茶、砂露',
    province: '云南',
    cities: ['潞西市', '瑞丽市', '梁河县'],
  },
  {
    name: '保安族',
    color: '#c2185b',
    mainFood: '手抓肉、馓子',
    province: '甘肃',
    cities: ['积石山县', '临夏市', '和政县'],
  },
  {
    name: '裕固族',
    color: '#0097a7',
    mainFood: '手抓肉、酥油茶',
    province: '甘肃',
    cities: ['肃南县', '张掖市', '武威市'],
  },
  {
    name: '乌孜别克族',
    color: '#ce93d8',
    mainFood: '烤全羊、抓饭',
    province: '新疆',
    cities: ['乌鲁木齐市', '伊宁市', '喀什市'],
  },
  {
    name: '俄罗斯族',
    color: '#b0bec5',
    mainFood: '列巴、奶制品',
    province: '新疆',
    cities: ['塔城市', '伊宁市', '乌鲁木齐市'],
  },
  {
    name: '鄂温克族',
    color: '#ff7043',
    mainFood: '手把肉、驯鹿奶',
    province: '内蒙古',
    cities: ['鄂温克旗', '牙克石市', '海拉尔市'],
  },
  {
    name: '塔塔尔族',
    color: '#8d6e63',
    mainFood: '古拜底埃、馕坑肉',
    province: '新疆',
    cities: ['乌鲁木齐市', '伊宁市', '塔城市'],
  },
  {
    name: '独龙族',
    color: '#26a69a',
    mainFood: '董雷、侠辣',
    province: '云南',
    cities: ['贡山县', '福贡县', '维西县'],
  },
  {
    name: '赫哲族',
    color: '#5c6bc0',
    mainFood: '杀生鱼、炒鱼毛',
    province: '黑龙江',
    cities: ['同江市', '抚远市', '饶河县'],
  },
  {
    name: '门巴族',
    color: '#78909c',
    mainFood: '荞麦饼、糌粑',
    province: '西藏',
    cities: ['错那县', '墨脱县', '林芝市'],
  },
  {
    name: '珞巴族',
    color: '#a1887f',
    mainFood: '手抓饭、烤肉',
    province: '西藏',
    cities: ['米林县', '墨脱县', '察隅县'],
  },
  {
    name: '哈尼族',
    color: '#ff8a65',
    mainFood: '竹筒鸡、腌肉',
    province: '云南',
    cities: ['红河县', '墨江县', '普洱市'],
  },
  {
    name: '土家族',
    color: '#aed581',
    mainFood: '腊肉、油茶汤',
    province: '湖北',
    cities: ['恩施市', '张家界市', '湘西州'],
  },
  {
    name: '白族',
    color: '#4dd0e1',
    mainFood: '乳扇、生皮',
    province: '云南',
    cities: ['大理市', '剑川县', '鹤庆县'],
  },
  {
    name: '僜人',
    color: '#b39ddb',
    mainFood: '手抓饭、烤肉',
    province: '西藏',
    cities: ['察隅县', '墨脱县'],
  },
  {
    name: '克孜勒苏柯尔克孜',
    color: '#f48fb1',
    mainFood: '手抓饭、马肉',
    province: '新疆',
    cities: ['阿图什市', '阿克陶县', '乌恰县'],
  },
  {
    name: '未识别民族',
    color: '#90a4ae',
    mainFood: '各地不同',
    province: '各地',
    cities: ['主要分布地'],
  },
]

let mapInstance = null
let overlayList = []
let selectedIndex = -1

function initBaiduMap() {
  const mapContainer = document.getElementById('mapContainer')
  if (!mapContainer) {
    setTimeout(initBaiduMap, 100)
    return
  }

  if (typeof BMapGL === 'undefined') {
    setTimeout(initBaiduMap, 100)
    return
  }

  try {
    mapInstance = new BMapGL.Map(mapContainer, { restrictCenter: false })
    mapInstance.centerAndZoom(new BMapGL.Point(105, 36), 5)
    mapInstance.enableScrollWheelZoom(true)
    mapInstance.addControl(new BMapGL.NavigationControl())
    mapInstance.addControl(new BMapGL.ScaleControl())
    console.log('56个少数民族非遗美食地图已启动')
  } catch (error) {
    console.error('百度地图初始化失败:', error)
  }
}

function clearOverlays() {
  overlayList.forEach((item) => {
    if (item.marker && mapInstance) mapInstance.removeOverlay(item.marker)
    if (item.label && mapInstance) mapInstance.removeOverlay(item.label)
    if (item.polygon && mapInstance) mapInstance.removeOverlay(item.polygon)
  })
  overlayList = []
}

function focusOnMap(index) {
  if (!mapInstance) return

  selectedIndex = index
  clearOverlays()

  document.querySelectorAll('.ethnic-item').forEach((el, i) => {
    el.classList.toggle('active', i === index)
  })

  const ethnic = ethnicData[index]

  const bdary = new BMapGL.Boundary()
  bdary.get(ethnic.province, (rs) => {
    if (!rs || rs.boundaries.length === 0) {
      console.warn('未找到该省份边界')
      return
    }

    const pointArray = []
    rs.boundaries.forEach((boundary) => {
      const ply = new BMapGL.Polygon(boundary, {
        strokeWeight: 2,
        strokeColor: ethnic.color,
        fillColor: ethnic.color,
        fillOpacity: 0.15,
      })
      mapInstance.addOverlay(ply)
      overlayList.push({ polygon: ply })
      pointArray.push(...ply.getPath())
    })

    if (ethnic.cities.length > 0) {
      const cityGeo = new BMapGL.Geocoder()
      ethnic.cities.forEach((cityName, cityIndex) => {
        cityGeo.getPoint(cityName, (point) => {
          if (!point) return

          const pt = new BMapGL.Point(point.lng, point.lat)

          const marker = new BMapGL.Marker3D(pt, Math.round(50000 + cityIndex * 20000), {
            size: 50,
            shape: 'BMAP_SHAPE_CIRCLE',
            fillColor: ethnic.color,
            fillOpacity: 0.8,
          })

          const label = new BMapGL.Label(cityName, {
            position: pt,
            offset: new BMapGL.Size(-25, -35),
          })
          label.setStyle({
            color: ethnic.color,
            fontSize: '12px',
            backgroundColor: 'rgba(255,255,255,0.9)',
            border: `1px solid ${ethnic.color}`,
            borderRadius: '4px',
            padding: '2px 6px',
            fontWeight: 'bold',
          })

          marker.addEventListener('mouseover', () => marker.setFillOpacity(1))
          marker.addEventListener('mouseout', () => marker.setFillOpacity(0.8))

          const infoWindow = new BMapGL.InfoWindow(`
            <div style="padding: 10px; min-width: 180px;">
              <h3 style="margin: 0 0 8px 0; color: ${ethnic.color};">${ethnic.name}</h3>
              <p style="margin: 4px 0; color: #666;">代表美食：</p>
              <p style="margin: 0; color: #333; font-weight: bold;">${ethnic.mainFood}</p>
              <p style="margin: 4px 0 0 0; color: #888; font-size: 12px;">城市：${cityName}</p>
              <p style="margin: 2px 0 0 0; color: #888; font-size: 12px;">省份：${ethnic.province}</p>
              <button onclick="window.open('https://www.baidu.com/s?wd=${encodeURIComponent(ethnic.name + ' 非遗美食')}', '_blank')" style="margin-top: 12px; padding: 6px 16px; background: ${ethnic.color}; color: #fff; border: none; border-radius: 4px; cursor: pointer; font-size: 13px;">了解更多</button>
            </div>
          `)

          marker.addEventListener('click', () => mapInstance.openInfoWindow(infoWindow, pt))

          mapInstance.addOverlay(marker)
          mapInstance.addOverlay(label)
          overlayList.push({ marker, label })
        })
      })
    }

    mapInstance.setViewport(pointArray, { margins: [50, 50, 50, 50] })
  })
}

function renderEthnicList() {
  const ethnicList = document.getElementById('ethnicList')
  if (!ethnicList) return

  ethnicList.innerHTML = ethnicData
    .map(
      (item, index) => `
      <div class="ethnic-item" data-index="${index}" style="border-left-color: ${item.color}">
        <div class="ethnic-name" style="color: ${item.color}">${item.name}</div>
        <div class="ethnic-info">${item.mainFood}</div>
      </div>
    `,
    )
    .join('')

  ethnicList.addEventListener('click', (e) => {
    const item = e.target.closest('.ethnic-item')
    if (item) {
      const index = parseInt(item.dataset.index, 10)
      focusOnMap(index)
    }
  })
}

document.addEventListener('DOMContentLoaded', () => {
  renderEthnicList()
  initBaiduMap()
})
