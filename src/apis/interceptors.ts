import axios from 'axios'
import type { AxiosError, AxiosResponse, InternalAxiosRequestConfig } from 'axios'
import type { ApiResponse } from '@/apis/types/types'
import HttpError from '@/apis/types/HttpError'
import BusinessError from '@/apis/types/BusinessError'

/**
 * 设置请求拦截器，自动在请求头中添加 Authorization token
 * @param instance - Axios 实例
 */
export function setupRequestInterceptor(instance: ReturnType<typeof axios.create>) {
  instance.interceptors.request.use(
    (config: InternalAxiosRequestConfig) => {
      const token = localStorage.getItem('token')
      if (token && config.headers) {
        config.headers.Authorization = `Bearer ${token}`
      }
      return config
    },
    (error: AxiosError) => {
      return Promise.reject(new HttpError(error))
    },
  )
}

/**
 * 设置响应拦截器，处理业务错误和 HTTP 错误
 * @param instance - Axios 实例
 */
export function setupResponseInterceptor(instance: ReturnType<typeof axios.create>) {
  instance.interceptors.response.use(
    (response: AxiosResponse<ApiResponse>) => {
      const { code } = response.data
      if (code === 200) {
        return response
      }
      return Promise.reject(new BusinessError(response.data))
    },
    (error: AxiosError) => {
      return Promise.reject(new HttpError(error))
    },
  )
}
