import type { ApiResponse } from '@/apis/types/types'
import type { AxiosRequestConfig } from 'axios'
import HttpError from '@/apis/types/HttpError'
import BusinessError from '@/apis/types/BusinessError'
import { message } from 'ant-design-vue'
import axios from 'axios'
import { setupRequestInterceptor, setupResponseInterceptor } from '@/apis/interceptors'

const httpInstance = axios.create({
  baseURL: '/api',
  timeout: 60000,
  headers: {
    'Content-Type': 'application/json',
  },
})

setupRequestInterceptor(httpInstance)
setupResponseInterceptor(httpInstance)

/**
 * 全局错误处理方法，识别已知的业务错误和 HTTP 错误并自动提示用户
 * @param error - 待处理的错误对象
 */
export function handleAppError(error: unknown) {
  if (error instanceof BusinessError) {
    message.error(error.message)
  } else if (error instanceof HttpError) {
    message.error(error.message)
  }
}

/**
 * 发送 GET 请求
 * @param url - 请求地址
 * @param params - URL 查询参数
 * @param config - 额外的 Axios 请求配置
 * @returns Promise，解析为 ApiResponse<T> 类型的响应数据
 */
export async function GET<T = any>(url: string, params?: Record<string, any>, config?: AxiosRequestConfig): Promise<ApiResponse<T>> {
  const res = await httpInstance.get(url, { params, ...config })
  return res.data
}

/**
 * 发送 POST 请求
 * @param url - 请求地址
 * @param data - 请求体数据
 * @param config - 额外的 Axios 请求配置
 * @returns Promise，解析为 ApiResponse<T> 类型的响应数据
 */
export async function POST<T = any>(url: string, data?: Record<string, any>, config?: AxiosRequestConfig): Promise<ApiResponse<T>> {
  const res = await httpInstance.post(url, data, config)
  return res.data
}

/**
 * 发送 PUT 请求
 * @param url - 请求地址
 * @param data - 请求体数据
 * @param config - 额外的 Axios 请求配置
 * @returns Promise，解析为 ApiResponse<T> 类型的响应数据
 */
export async function PUT<T = any>(url: string, data?: Record<string, any>, config?: AxiosRequestConfig): Promise<ApiResponse<T>> {
  const res = await httpInstance.put(url, data, config)
  return res.data
}

/**
 * 发送 DELETE 请求
 * @param url - 请求地址
 * @param params - URL 查询参数
 * @param config - 额外的 Axios 请求配置
 * @returns Promise，解析为 ApiResponse<T> 类型的响应数据
 */
export async function DELETE<T = any>(url: string, params?: Record<string, any>, config?: AxiosRequestConfig): Promise<ApiResponse<T>> {
  const res = await httpInstance.delete(url, { params, ...config })
  return res.data
}

export default httpInstance
