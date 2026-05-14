const UserDatabase = {
  dbName: 'FoodAppDB',
  dbVersion: 1,
  db: null,
  // 初始化数据库
  async initDatabase() {
    return new Promise((resolve, reject) => {
      const request = indexedDB.open(this.dbName, this.dbVersion)

      request.onerror = function (event) {
        console.error('IndexedDB打开失败:', event)
        reject(new Error('IndexedDB打开失败'))
      }

      request.onsuccess = (event) => {
        this.db = event.target.result
        console.log('IndexedDB初始化成功')
        resolve(true)
      }

      request.onupgradeneeded = (event) => {
        const db = event.target.result
        if (!db.objectStoreNames.contains('users')) {
          db.createObjectStore('users', { keyPath: 'username' })
        }
      }
    })
  },
  // 获取用户信息
  async getUser(username) {
    if (!this.db) await this.initDatabase()
    return new Promise((resolve, reject) => {
      const transaction = this.db.transaction(['users'], 'readonly')
      const store = transaction.objectStore('users')
      const request = store.get(username)
      request.onsuccess = () => resolve(request.result)
      request.onerror = () => reject(request.error)
    })
  },
  // 添加用户
  async addUser(user) {
    if (!this.db) await this.initDatabase()
    return new Promise((resolve, reject) => {
      const transaction = this.db.transaction(['users'], 'readwrite')
      const store = transaction.objectStore('users')
      const request = store.add(user)
      request.onsuccess = () => resolve(true)
      request.onerror = () => reject(request.error)
    })
  },
  // 更新用户信息
  async updateUser(user) {
    if (!this.db) await this.initDatabase()
    return new Promise((resolve, reject) => {
      const transaction = this.db.transaction(['users'], 'readwrite')
      const store = transaction.objectStore('users')
      const request = store.put(user)
      request.onsuccess = () => resolve(true)
      request.onerror = () => reject(request.error)
    })
  },
}
