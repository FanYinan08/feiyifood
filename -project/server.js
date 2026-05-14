const express = require('express')
const path = require('path')

const app = express()
const PORT = process.env.PORT || 3000

app.use(express.static(path.join(__dirname, 'dist')))

app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'dist', 'index.html'))
})

app.listen(PORT, () => {
  console.log(`==========================================`)
  console.log(`  民族食韵 · 生产服务器`)
  console.log(`==========================================`)
  console.log(`  Server running at: http://localhost:${PORT}`)
  console.log(`  Serving from: ${path.join(__dirname, 'dist')}`)
  console.log(`==========================================`)
  console.log(`  Press Ctrl+C to stop the server`)
  console.log(`==========================================`)
})
