import { createApp } from 'vue'
import App from '@/App.vue'
import router from '@/router'
import pinia from '@/stores'
import { handleAppError } from '@/apis/request'
import '@/style.css'

const app = createApp(App)

// Vue 组件内的未捕获错误处理
app.config.errorHandler = (err: unknown) => {
  console.error('[Vue Error]', err)
  handleAppError(err)
}

// Promise 未处理的拒绝（reject）错误监听
window.addEventListener('unhandledrejection', (event: PromiseRejectionEvent) => {
  const error: unknown = event.reason
  console.error('[Unhandled Rejection]', error)
  handleAppError(error)
  event.preventDefault()
})

// 全局 JS 运行时错误监听（如语法错误、资源加载失败等）
window.addEventListener('error', (event) => {
  console.error('[Global Error]', event.error)
})

app.use(pinia)
app.use(router)
app.mount('#app')
