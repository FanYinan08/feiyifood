// 非遗主题配置 - 添加跳转链接
const segments = [
  { name: '首页', color: '#c94a3a', url: './jies.html' },
  { name: '知识图谱', color: '#e6c45a', url: './knowledge.html' },
  { name: '走进非遗', color: '#2a7a8c', url: './heping.html' },
  { name: '起源', color: '#3d8c6a', url: './qiyuan.html' },
  { name: '登录', color: '#7a4a8a', url: './long.html' },
]

let currentIndex = 0
let alignedIndex = -1
let rotation = 0
let isAnimating = false

const donutWheel = document.getElementById('donutWheel')
const segmentsContainer = document.getElementById('segments')
const centerTitle = document.getElementById('centerTitle')
const centerSubtitle = document.getElementById('centerSubtitle')

const cx = 200,
  cy = 200
const innerRadius = 72
const outerRadius = 180
const gap = 4

// 创建扇形路径
function createSegmentPath(index) {
  const segmentCount = segments.length
  const anglePerSegment = 360 / segmentCount
  const startAngle = -135 + index * anglePerSegment + gap / 2
  const endAngle = -135 + (index + 1) * anglePerSegment - gap / 2

  const startRad = (startAngle * Math.PI) / 180
  const endRad = (endAngle * Math.PI) / 180

  const outerStartX = cx + outerRadius * Math.cos(startRad)
  const outerStartY = cy + outerRadius * Math.sin(startRad)
  const outerEndX = cx + outerRadius * Math.cos(endRad)
  const outerEndY = cy + outerRadius * Math.sin(endRad)

  const innerStartX = cx + innerRadius * Math.cos(startRad)
  const innerStartY = cy + innerRadius * Math.sin(startRad)
  const innerEndX = cx + innerRadius * Math.cos(endRad)
  const innerEndY = cy + innerRadius * Math.sin(endRad)

  return `
        M ${outerStartX} ${outerStartY}
        A ${outerRadius} ${outerRadius} 0 0 1 ${outerEndX} ${outerEndY}
        L ${innerEndX} ${innerEndY}
        A ${innerRadius} ${innerRadius} 0 0 0 ${innerStartX} ${innerStartY}
        Z
    `
}

// 计算文字位置
function getTextPosition(index) {
  const segmentCount = segments.length
  const anglePerSegment = 360 / segmentCount
  const midAngle = -135 + index * anglePerSegment + anglePerSegment / 2
  const midRad = (midAngle * Math.PI) / 180
  const textRadius = (innerRadius + outerRadius) / 2

  return {
    x: cx + textRadius * Math.cos(midRad),
    y: cy + textRadius * Math.sin(midRad),
    angle: midAngle + 90,
  }
}

// 生成所有扇形
function generateSegments() {
  segmentsContainer.innerHTML = ''

  for (let i = 0; i < segments.length; i++) {
    const path = createSegmentPath(i)
    const textPos = getTextPosition(i)

    const g = document.createElementNS('http://www.w3.org/2000/svg', 'g')
    g.classList.add('segment')
    g.setAttribute('data-index', i)

    // 主体填充 - 使用图片
    const mainPath = document.createElementNS('http://www.w3.org/2000/svg', 'path')
    mainPath.classList.add('segment-main')
    mainPath.setAttribute('d', path)
    mainPath.setAttribute('fill', `url(#img${i})`)
    mainPath.setAttribute('filter', 'url(#bevel)')

    // 暗色叠加层（让图片更有质感）
    const overlayPath = document.createElementNS('http://www.w3.org/2000/svg', 'path')
    overlayPath.setAttribute('d', path)
    overlayPath.setAttribute('fill', 'rgba(0, 0, 0, 0.3)')
    overlayPath.setAttribute('pointer-events', 'none')

    // 高光层
    const highlightPath = document.createElementNS('http://www.w3.org/2000/svg', 'path')
    highlightPath.setAttribute('d', path)
    highlightPath.setAttribute('fill', 'url(#highlight)')
    highlightPath.setAttribute('opacity', '0.4')
    highlightPath.setAttribute('pointer-events', 'none')

    // 边缘
    const edgePath = document.createElementNS('http://www.w3.org/2000/svg', 'path')
    edgePath.classList.add('segment-edge')
    edgePath.setAttribute('d', path)
    edgePath.setAttribute('fill', 'none')
    edgePath.setAttribute('stroke', 'url(#edge)')
    edgePath.setAttribute('stroke-width', '2.5')
    edgePath.setAttribute('pointer-events', 'none')

    // 文字组
    const textGroup = document.createElementNS('http://www.w3.org/2000/svg', 'g')
    textGroup.setAttribute('transform', `rotate(${textPos.angle}, ${textPos.x}, ${textPos.y})`)
    textGroup.setAttribute('pointer-events', 'none')

    // 文字背景（提高可读性）
    const textBg = document.createElementNS('http://www.w3.org/2000/svg', 'ellipse')
    textBg.setAttribute('cx', textPos.x)
    textBg.setAttribute('cy', textPos.y + 3)
    textBg.setAttribute('rx', '38')
    textBg.setAttribute('ry', '22')
    textBg.setAttribute('fill', 'rgba(0, 0, 0, 0.4)')
    textBg.setAttribute('filter', 'blur(8px)')

    // 主文字
    const mainText = document.createElementNS('http://www.w3.org/2000/svg', 'text')
    mainText.classList.add('segment-text')
    mainText.setAttribute('x', textPos.x)
    mainText.setAttribute('y', textPos.y - 5)
    mainText.setAttribute('text-anchor', 'middle')
    mainText.setAttribute('dominant-baseline', 'middle')
    mainText.textContent = segments[i].name

    // 副标题
    const subText = document.createElementNS('http://www.w3.org/2000/svg', 'text')
    subText.classList.add('segment-text-sub')
    subText.setAttribute('x', textPos.x)
    subText.setAttribute('y', textPos.y + 14)
    subText.setAttribute('text-anchor', 'middle')
    subText.setAttribute('dominant-baseline', 'middle')
    subText.textContent = segments[i].subtitle

    textGroup.appendChild(textBg)
    textGroup.appendChild(mainText)
    textGroup.appendChild(subText)

    g.appendChild(mainPath)
    g.appendChild(overlayPath)
    g.appendChild(highlightPath)
    g.appendChild(edgePath)
    g.appendChild(textGroup)

    // 点击事件
    g.addEventListener('click', (e) => {
      e.preventDefault()
      handleSegmentClick(i)
    })

    // 触摸事件支持
    g.addEventListener('touchend', (e) => {
      e.preventDefault()
      handleSegmentClick(i)
    })

    segmentsContainer.appendChild(g)
  }
}

// 处理扇形点击 - 核心逻辑修改
function handleSegmentClick(index) {
  // 如果正在动画中，忽略点击
  if (isAnimating) return

  // 情况1：点击的是已经对齐的扇形 -> 执行跳转
  if (index === alignedIndex) {
    // 执行页面跳转
    window.location.href = segments[index].url
    return
  }

  // 情况2：点击的是未对齐的扇形 -> 旋转对齐
  isAnimating = true

  const segmentAngle = 90
  const targetRotation = -index * segmentAngle

  // 计算最短路径
  let diff = targetRotation - rotation
  while (diff > 180) diff -= 360
  while (diff < -180) diff += 360

  rotation += diff
  donutWheel.style.transform = `rotate(${rotation}deg)`

  currentIndex = index

  // 动画结束后更新状态
  setTimeout(() => {
    alignedIndex = index // 标记此扇形已对齐
    isAnimating = false
    updateUI()
  }, 800) // 与CSS动画时长匹配

  // 立即更新部分UI（背景等）
  updateBackground()
  updateSegmentStyles()
}

// 更新背景
function updateBackground() {
  document.querySelectorAll('.bg-image').forEach((bg, i) => {
    bg.classList.toggle('active', i === currentIndex)
  })
}

// 更新扇形样式 - 修复金边bug
function updateSegmentStyles() {
  document.querySelectorAll('.segment').forEach((seg) => {
    const segIndex = parseInt(seg.getAttribute('data-index'))
    if (segIndex === currentIndex) {
      seg.classList.add('active')
    } else {
      seg.classList.remove('active')
    }
  })
}

// 更新UI
function updateUI() {
  // 更新页面背景
  updateBackground()

  // 更新扇形状态
  updateSegmentStyles()

  // 更新中心圆文字
  centerTitle.textContent = segments[currentIndex].name
  centerTitle.style.color = segments[currentIndex].color

  // 更新提示文字
  if (alignedIndex === currentIndex) {
    centerSubtitle.textContent = '再次点击进入'
    centerSubtitle.classList.add('ready')
  } else {
    centerSubtitle.textContent = '点击选择'
    centerSubtitle.classList.remove('ready')
  }
}

// 初始化
function init() {
  generateSegments()

  // 初始状态：第一个扇形对齐
  currentIndex = 0
  alignedIndex = 0 // 初始时第一个扇形已对齐

  updateUI()
}

init()
