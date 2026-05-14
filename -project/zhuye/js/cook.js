const ethnicDishes = [
  { name: '酸菜鱼', ingredients: ['鱼肉', '白菜', '萝卜'], ethnic: '川菜', emoji: '🐟' },
  { name: '麻婆豆腐', ingredients: ['豆腐'], ethnic: '川菜', emoji: '🧈' },
  { name: '红烧肉', ingredients: ['猪肉'], ethnic: '浙菜', emoji: '🥩' },
  { name: '土豆烧牛肉', ingredients: ['土豆', '牛肉'], ethnic: '家常菜', emoji: '🥔' },
  { name: '番茄炒蛋', ingredients: ['番茄', '鸡蛋'], ethnic: '家常菜', emoji: '🍅' },
  { name: '青椒肉丝', ingredients: ['青椒', '猪肉'], ethnic: '川菜', emoji: '🫑' },
  { name: '红烧茄子', ingredients: ['茄子'], ethnic: '家常菜', emoji: '🍆' },
  { name: '萝卜炖牛腩', ingredients: ['萝卜', '牛肉'], ethnic: '粤菜', emoji: '🥕' },
  { name: '洋葱炒肉', ingredients: ['洋葱', '猪肉'], ethnic: '家常菜', emoji: '🧅' },
  { name: '手抓饭', ingredients: ['羊肉', '大米'], ethnic: '维吾尔族', emoji: '🍖' },
  { name: '大盘鸡', ingredients: ['鸡肉', '土豆'], ethnic: '新疆菜', emoji: '🍗' },
  { name: '竹筒饭', ingredients: ['大米'], ethnic: '傣族', emoji: '🍚' },
  { name: '拉面', ingredients: ['面粉'], ethnic: '西北面食', emoji: '🍜' },
  { name: '五色糯米饭', ingredients: ['糯米'], ethnic: '壮族', emoji: '🍙' },
  { name: '菠萝饭', ingredients: ['大米'], ethnic: '傣族', emoji: '🍍' },
  { name: '腊排骨', ingredients: ['猪肉'], ethnic: '纳西族', emoji: '🦴' },
  { name: '酸汤鱼', ingredients: ['鱼肉'], ethnic: '苗族', emoji: '🐟' },
  { name: '泡菜', ingredients: ['白菜'], ethnic: '朝鲜族', emoji: '🥬' },
  { name: '打糕', ingredients: ['糯米'], ethnic: '朝鲜族', emoji: '🍡' },
  { name: '奶茶', ingredients: ['牛奶'], ethnic: '蒙古族', emoji: '🥛' },
  { name: '手把肉', ingredients: ['羊肉'], ethnic: '蒙古族', emoji: '🍖' },
  { name: '萨其玛', ingredients: ['面粉', '鸡蛋'], ethnic: '满族', emoji: '🍰' },
  { name: '酥油茶', ingredients: ['牛奶'], ethnic: '藏族', emoji: '🍵' },
  { name: '糌粑', ingredients: ['大麦'], ethnic: '藏族', emoji: '🫓' },
  { name: '油茶', ingredients: ['大米', '花生'], ethnic: '瑶族', emoji: '🍵' },
  { name: '粽粑', ingredients: ['糯米'], ethnic: '土家族', emoji: '🍙' },
  { name: '乌米饭', ingredients: ['糯米'], ethnic: '畲族', emoji: '🍚' },
  { name: '鸡肉烂饭', ingredients: ['鸡肉', '大米'], ethnic: '佤族', emoji: '🍗' },
  { name: '烤全羊', ingredients: ['羊肉'], ethnic: '新疆', emoji: '🐑' },
  { name: '凉皮', ingredients: ['面粉'], ethnic: '陕西', emoji: '🍜' },
]

let selectedIngredients = []
let matchedDishes = []
let selectedDish = null

function findMatchingDishes() {
  if (selectedIngredients.length === 0) return []

  return ethnicDishes.filter((dish) => {
    return dish.ingredients.some((ing) => selectedIngredients.includes(ing))
  })
}

function updateSelectedDisplay() {
  const display = selectedIngredients.length > 0 ? selectedIngredients.join('、') : '未选择'
  document.getElementById('selectedIngredients').textContent = display
  document.getElementById('toStep2').disabled = selectedIngredients.length === 0
}

function toggleIngredient(card) {
  const ingredient = card.dataset.ingredient
  card.classList.toggle('selected')

  if (card.classList.contains('selected')) {
    if (!selectedIngredients.includes(ingredient)) {
      selectedIngredients.push(ingredient)
    }
  } else {
    selectedIngredients = selectedIngredients.filter((i) => i !== ingredient)
  }

  updateSelectedDisplay()
}

function showStep(stepNum) {
  document.querySelectorAll('.content-section').forEach((section) => {
    section.classList.add('hidden')
  })
  document.querySelectorAll('.step').forEach((step) => {
    step.classList.remove('active')
    if (parseInt(step.dataset.step) <= stepNum) {
      step.classList.add('active')
    }
  })
  document.getElementById(`step${stepNum}`).classList.remove('hidden')
}

function renderMatchedDishes() {
  const container = document.getElementById('matchedDishes')
  matchedDishes = findMatchingDishes()

  if (matchedDishes.length === 0) {
    container.innerHTML = `
      <div class="loading-placeholder">
        <i class="fas fa-search"></i>
        <p>未找到匹配的非遗美食，请尝试其他食材</p>
      </div>
    `
    document.getElementById('toStep3').disabled = true
    return
  }

  container.innerHTML = matchedDishes
    .map(
      (dish, index) => `
      <div class="dish-card" data-index="${index}">
        <div class="dish-thumb">${dish.emoji}</div>
        <div class="dish-info">
          <h4>${dish.name}</h4>
          <p>可用食材: ${dish.ingredients.join('、')}</p>
          <p class="ethnic">${dish.ethnic}</p>
        </div>
      </div>
    `
    )
    .join('')

  document.getElementById('toStep3').disabled = true

  container.querySelectorAll('.dish-card').forEach((card) => {
    card.addEventListener('click', () => selectDish(card))
  })
}

function selectDish(card) {
  document.querySelectorAll('.dish-card').forEach((c) => c.classList.remove('selected'))
  card.classList.add('selected')

  const index = parseInt(card.dataset.index)
  selectedDish = matchedDishes[index]

  document.getElementById('toStep3').disabled = false
}

function updateVideoSection() {
  const preview = document.getElementById('videoPreview')
  const searchInput = document.getElementById('searchInput')
  const searchBtn = document.getElementById('searchBtn')

  if (selectedDish) {
    preview.classList.add('has-dish')
    preview.querySelector('p').textContent = selectedDish.name

    const searchKeyword = `${selectedDish.name} ${selectedDish.ethnic} 非遗美食 制作教程`
    searchInput.value = searchKeyword
    searchBtn.href = `https://search.bilibili.com/all?keyword=${encodeURIComponent(searchKeyword)}`
  } else {
    preview.classList.remove('has-dish')
    preview.querySelector('p').textContent = '选择一道美食开始学习'
    searchInput.value = ''
    searchBtn.href = '#'
  }
}

function resetAll() {
  selectedIngredients = []
  matchedDishes = []
  selectedDish = null

  document.querySelectorAll('.ingredient-card').forEach((c) => c.classList.remove('selected'))
  document.querySelectorAll('.dish-card').forEach((c) => c.classList.remove('selected'))

  updateSelectedDisplay()
  document.getElementById('toStep3').disabled = true
}

document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.ingredient-card').forEach((card) => {
    card.addEventListener('click', () => toggleIngredient(card))
  })

  document.getElementById('toStep2').addEventListener('click', () => {
    renderMatchedDishes()
    showStep(2)
  })

  document.getElementById('toStep1Prev').addEventListener('click', () => {
    resetAll()
    showStep(1)
  })

  document.getElementById('toStep3').addEventListener('click', () => {
    updateVideoSection()
    showStep(3)
  })

  document.getElementById('toStep2Prev').addEventListener('click', () => {
    showStep(2)
  })
})
