// ==================== 获取DOM元素 ====================
const modalOverlay = document.getElementById('modalOverlay')
const registerModalOverlay = document.getElementById('registerModalOverlay')
const openModalBtn = document.querySelector('.open-modal-btn')
const closeBtn = document.getElementById('closeBtn')
const registerCloseBtn = document.getElementById('registerCloseBtn')
const loginForm = document.getElementById('loginForm')
const registerForm = document.getElementById('registerForm')
const successMessage = document.getElementById('successMessage')
const registerSuccessMessage = document.getElementById('registerSuccessMessage')
const registerLink = document.getElementById('registerLink')
const loginLink = document.getElementById('loginLink')
const welcomeUser = document.getElementById('welcomeUser')
const newUsername = document.getElementById('newUsername')

let isDatabaseReady = false

// ==================== 初始化数据库 ====================
async function initDB() {
  try {
    isDatabaseReady = await UserDatabase.initDatabase()
    console.log('数据库就绪:', isDatabaseReady)
    return isDatabaseReady
  } catch (error) {
    console.error('数据库初始化失败:', error)
    return false
  }
}

// ==================== 初始化标签动画 ====================
function initLabelAnimation() {
  const labels = document.querySelectorAll('.hez1 label')
  labels.forEach((label) => {
    const text = label.innerText.trim()
    label.innerHTML = text
      .split('')
      .map((letter, idx) => {
        if (letter === ' ') {
          return `<span style="transition-delay:${idx * 50}ms">&nbsp;</span>`
        }
        return `<span style="transition-delay:${idx * 50}ms">${letter}</span>`
      })
      .join('')
  })
}

// ==================== 重置标签位置函数 ====================
function resetLabels() {
  const inputs = document.querySelectorAll('.hez1 input')
  inputs.forEach((input) => {
    input.value = ''
    input.blur()
  })
}

// ==================== 关闭所有模态框 ====================
function closeAllModals() {
  modalOverlay.style.display = 'none'
  registerModalOverlay.style.display = 'none'
}

// ==================== 打开登录模态框 ====================
openModalBtn.addEventListener('click', function () {
  modalOverlay.style.display = 'flex'
  loginForm.reset()
  resetLabels()
  registerSuccessMessage.style.display = 'none'
  successMessage.style.display = 'none'
  setTimeout(() => {
    document.getElementById('username').focus()
  }, 300)
})

// ==================== 关闭登录模态框 ====================
closeBtn.addEventListener('click', function () {
  modalOverlay.style.display = 'none'
})

// ==================== 关闭注册模态框 ====================
registerCloseBtn.addEventListener('click', function () {
  registerModalOverlay.style.display = 'none'
})

// ==================== 点击模态框外部关闭 ====================
modalOverlay.addEventListener('click', function (event) {
  if (event.target === modalOverlay) {
    modalOverlay.style.display = 'none'
  }
})

registerModalOverlay.addEventListener('click', function (event) {
  if (event.target === registerModalOverlay) {
    registerModalOverlay.style.display = 'none'
  }
})

// ==================== 打开注册模态框 ====================
registerLink.addEventListener('click', function (event) {
  event.preventDefault()
  closeAllModals()
  registerModalOverlay.style.display = 'flex'
  registerForm.reset()
  resetLabels()
  registerSuccessMessage.style.display = 'none'
  setTimeout(() => {
    document.getElementById('regUsername').focus()
  }, 300)
})

// ==================== 打开登录模态框（从注册页面） ====================
loginLink.addEventListener('click', function (event) {
  event.preventDefault()
  closeAllModals()
  modalOverlay.style.display = 'flex'
  loginForm.reset()
  resetLabels()
  setTimeout(() => {
    document.getElementById('username').focus()
  }, 300)
})

// ==================== 注册表单提交 ====================
registerForm.addEventListener('submit', async function (event) {
  event.preventDefault()

  // if (!isDatabaseReady) {
  //   alert("数据库初始化中，请稍后再试");
  //   return;
  // }

  const username = document.getElementById('regUsername').value.trim()
  const password = document.getElementById('regPassword').value
  const confirmPassword = document.getElementById('regConfirmPassword').value
  const email = document.getElementById('regEmail').value.trim()

  if (username.length < 3) {
    alert('用户名至少需要3个字符')
    return
  }

  if (password.length < 6) {
    alert('密码至少需要6个字符')
    return
  }

  if (password !== confirmPassword) {
    alert('两次输入的密码不一致')
    document.getElementById('regConfirmPassword').value = ''
    document.getElementById('regConfirmPassword').focus()
    return
  }

  try {
    const userData = {
      username: username,
      password: password,
      email: email,
    }

    const res = await axios.post('http://127.0.0.1:8000/api/user/register/', userData)

    if (res.data && res.data.user) {
      registerModalOverlay.style.display = 'none'
      newUsername.textContent = username
      registerSuccessMessage.style.display = 'block'
      setTimeout(() => {
        registerSuccessMessage.style.display = 'none'
        modalOverlay.style.display = 'flex'
      }, 2000)
    }
  } catch (err) {
    console.error('注册失败', err)
    alert(err.response?.data?.error || '注册失败，请重试')
  }
})

// ==================== 登录表单提交 ====================
loginForm.addEventListener('submit', async function (event) {
  event.preventDefault()

  const username = document.getElementById('username').value.trim()
  const password = document.getElementById('password').value

  try {
    const res = await axios.post('http://127.0.0.1:8000/api/user/login/', {
      username: username,
      password: password,
    })

    if (res.data && res.data.token) {
      localStorage.setItem('token', res.data.token)
      localStorage.setItem('user', JSON.stringify(res.data.user))

      modalOverlay.style.display = 'none'
      welcomeUser.textContent = res.data.user.nickname || res.data.user.username
      successMessage.style.display = 'block'
      setTimeout(() => {
        successMessage.style.display = 'none'
        window.location.href = 'baidu.html'
      }, 1500)
    }
  } catch (err) {
    console.error('登录错误', err)
    alert(err.response?.data?.error || '登录失败，请重试')
    document.getElementById('password').value = ''
    document.getElementById('password').focus()
  }
})

// ==================== 键盘事件 ====================
document.addEventListener('keydown', function (event) {
  if (event.key === 'Escape') {
    if (modalOverlay.style.display === 'flex') {
      modalOverlay.style.display = 'none'
    }
    if (registerModalOverlay.style.display === 'flex') {
      registerModalOverlay.style.display = 'none'
    }
  }
})

// ==================== 页面加载完成后初始化 ====================
document.addEventListener('DOMContentLoaded', async function () {
  initLabelAnimation()
  await initDB()

  if (isDatabaseReady) {
    console.log('用户数据库已就绪，可以进行注册和登录')
  }
})
