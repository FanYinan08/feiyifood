;(function () {
  'use strict'

  var chart = null
  var currentDishId = 1
  var allDishes = []
  var API_BASE = 'http://127.0.0.1:8000/api/knowledge'

  var typeNames = {
    ethnic: '民族',
    region: '地域',
    ingredient: '食材',
    technique: '技法',
    custom: '习俗',
    legend: '传说',
    history: '历史渊源',
  }

  var ethnicEmojis = {
    蒙古族: '🐴',
    藏族: '🏔️',
    维吾尔族: '🍇',
    苗族: '🌾',
    壮族: '🌈',
    回族: '🌙',
    彝族: '🔥',
    满族: '🦅',
    瑶族: '🎋',
    傣族: '🎋',
    黎族: '🌴',
    朝鲜族: '🥬',
    哈萨克族: '🐎',
    傈僳族: '⛰️',
    东乡族: '🐑',
    佤族: '🍄',
    畲族: '🌸',
    高山族: '⛰️',
    拉祜族: '🍵',
    水族: '🐟',
    纳西族: '🏔️',
    景颇族: '🐂',
    柯尔克孜族: '🐑',
    土族: '🌾',
    达斡尔族: '🦌',
    仫佬族: '🍶',
    羌族: '🏔️',
    布朗族: '🍃',
    毛南族: '🌾',
    撒拉族: '🍵',
    塔吉克族: '🦅',
    阿昌族: '🏔️',
    普米族: '🐑',
    怒族: '🍶',
    京族: '🐟',
    基诺族: '🌿',
    德昂族: '🍃',
    保安族: '🔪',
    裕固族: '🐑',
    乌孜别克族: '🍖',
    俄罗斯族: '🍞',
    鄂温克族: '🦌',
    塔塔尔族: '🍖',
    独龙族: '🌿',
    赫哲族: '🐟',
    门巴族: '🏔️',
    珞巴族: '🌾',
    哈尼族: '🍃',
    土家族: '🌶️',
    白族: '🦋',
    僜人: '🏔️',
    克孜勒苏柯尔克孜: '🐎',
    未识别民族: '❓',
  }

  function getDishEmoji(ethnic) {
    return ethnicEmojis[ethnic] || '🍽️'
  }

  function initChart() {
    var chartDom = document.getElementById('graphChart')
    if (!chartDom) {
      console.error('找不到图表容器')
      return
    }
    if (chart) {
      chart.dispose()
    }
    chart = echarts.init(chartDom, null, {
      renderer: 'canvas',
      useDirtyRect: false,
    })
    console.log('图表初始化完成')
  }

  function loadGraphData(dishId) {
    var url = API_BASE + '/graph/' + dishId + '/'
    fetch(url)
      .then(function (response) {
        return response.json()
      })
      .then(function (jsonData) {
        if (jsonData.code === 200) {
          renderGraph(jsonData.data)
        }
      })
      .catch(function (err) {
        console.error('加载失败:', err)
      })
  }

  function loadDishList() {
    var url = API_BASE + '/dishes/'
    fetch(url)
      .then(function (response) {
        return response.json()
      })
      .then(function (jsonData) {
        if (jsonData.code === 200) {
          allDishes = jsonData.data
          renderDishList(allDishes)
        }
      })
      .catch(function (err) {
        console.error('加载菜品列表失败:', err)
      })
  }

  function renderDishList(dishes) {
    var listEl = document.getElementById('dishList')
    if (!listEl) return
    listEl.innerHTML = ''

    if (dishes.length === 0) {
      listEl.innerHTML =
        '<div style="color:#888;text-align:center;padding:20px 0;font-size:0.9rem;">未找到匹配结果</div>'
      return
    }

    dishes.forEach(function (dish) {
      var item = document.createElement('div')
      item.className = 'dish-item' + (dish.id === currentDishId ? ' active' : '')
      item.dataset.id = dish.id
      item.innerHTML =
        '<span class="dish-emoji">' +
        getDishEmoji(dish.ethnic) +
        '</span>' +
        '<span class="dish-name">' +
        dish.name +
        '</span>' +
        '<span class="dish-ethnic-tag">' +
        dish.ethnic +
        '</span>'

      item.addEventListener('click', function () {
        document.querySelectorAll('.dish-item').forEach(function (i) {
          i.classList.remove('active')
        })
        item.classList.add('active')
        currentDishId = parseInt(item.dataset.id, 10)
        loadGraphData(currentDishId)
      })

      listEl.appendChild(item)
    })
  }

  function filterDishes(keyword) {
    if (!keyword) {
      renderDishList(allDishes)
      return
    }
    var kw = keyword.toLowerCase()
    var filtered = allDishes.filter(function (dish) {
      return (
        dish.name.toLowerCase().indexOf(kw) !== -1 ||
        dish.ethnic.toLowerCase().indexOf(kw) !== -1 ||
        dish.region.toLowerCase().indexOf(kw) !== -1
      )
    })
    renderDishList(filtered)
  }

  function renderGraph(graphData) {
    if (!chart) {
      console.error('图表实例不存在')
      return
    }

    var option = {
      backgroundColor: 'transparent',
      animation: true,
      silent: false,
      draggable: true,
      series: {
        type: 'graph',
        layout: 'force',
        initLayout: 'circular',
        roam: true,
        draggable: true,
        focusNodeAdjacency: true,
        large: false,
        symbol: 'circle',
        symbolSize: 50,
        symbolSizeAccessor: function (data) {
          return data.symbolSize || 50
        },
        lineStyle: {
          color: '#d4af37',
          width: 2,
          type: 'solid',
          curveness: 0.3,
        },
        edgeSymbol: ['circle', 'arrow'],
        edgeSymbolSize: [8, 10],
        edgeLabel: {
          show: false,
        },
        label: {
          show: true,
          position: 'bottom',
          formatter: '{b}',
          color: '#f4e4ba',
          fontSize: 12,
        },
        emphasis: {
          focus: 'adjacency',
          scale: 1.5,
        },
        force: {
          repulsion: 150,
          gravity: 0.1,
          edgeLength: 120,
          layoutAnimation: true,
        },
        data: graphData.nodes.map(function (node) {
          return {
            id: String(node.id),
            name: node.name,
            symbolSize: node.symbolSize || 50,
            description: node.description || '',
            detail: node.detail || '',
            nodeType: node.nodeType || '',
            ethnic: node.ethnic || '',
            region: node.region || '',
            itemStyle: {
              color: node.itemStyle && node.itemStyle.color ? node.itemStyle.color : '#c94a3a',
            },
            category: node.category || 0,
          }
        }),
        links: graphData.links.map(function (link) {
          return {
            source: String(link.source),
            target: String(link.target),
            name: link.name || '',
            lineStyle: {
              color: '#d4af37',
              width: 2,
            },
          }
        }),
        categories: graphData.categories || [],
      },
    }

    chart.clear()
    chart.setOption(option, true)

    setTimeout(function () {
      chart.on('click', function (params) {
        console.log('点击:', params)
        if (params.dataType === 'node') {
          showNodeModal(params.data)
        }
      })
    }, 500)

    console.log('图表渲染完成')
  }

  function showNodeModal(node) {
    var modal = document.getElementById('nodeModal')
    var title = document.getElementById('modalTitle')
    var typeEl = document.getElementById('modalType')
    var descEl = document.getElementById('modalDesc')
    var detailEl = document.getElementById('modalDetail')

    if (title) title.textContent = node.name || '未知'
    if (typeEl)
      typeEl.textContent = node.id === 'dish' ? '非遗美食' : typeNames[node.nodeType] || '其他'
    if (descEl) descEl.textContent = node.description || ''

    if (detailEl) {
      if (node.id === 'dish') {
        detailEl.innerHTML =
          '<p><strong>民族：</strong>' +
          (node.ethnic || '-') +
          '</p><p><strong>地域：</strong>' +
          (node.region || '-') +
          '</p>'
      } else {
        detailEl.innerHTML = '<p>' + (node.detail || '暂无详细信息') + '</p>'
      }
    }

    if (modal) modal.classList.add('active')
  }

  function initEventListeners() {
    var modal = document.getElementById('nodeModal')
    var modalClose = document.getElementById('modalClose')
    var searchInput = document.getElementById('dishSearch')
    var clearSearch = document.getElementById('clearSearch')

    if (modalClose) {
      modalClose.addEventListener('click', function () {
        modal.classList.remove('active')
      })
    }

    if (modal) {
      modal.addEventListener('click', function (e) {
        if (e.target === modal) modal.classList.remove('active')
      })
    }

    if (searchInput) {
      searchInput.addEventListener('input', function () {
        var keyword = this.value
        if (clearSearch) clearSearch.classList.toggle('visible', keyword.length > 0)
        filterDishes(keyword)
      })
    }

    if (clearSearch) {
      clearSearch.addEventListener('click', function () {
        if (searchInput) searchInput.value = ''
        this.classList.remove('visible')
        filterDishes('')
      })
    }

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && modal) modal.classList.remove('active')
    })

    window.addEventListener('resize', function () {
      if (chart) chart.resize()
    })
  }

  function init() {
    console.log('初始化...')
    initChart()
    loadDishList()
    loadGraphData(1)
    initEventListeners()
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init)
  } else {
    init()
  }
})()
