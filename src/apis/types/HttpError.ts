import type { AxiosError } from 'axios'
import { HTTP_STATUS_MESSAGES } from '@/apis/constants/constants'

/**
 * HTTP 请求错误类，封装网络请求层面的异常信息
 * @param axiosError - Axios 原始错误对象
 */
export default class HttpError extends Error {
  readonly status?: number
  readonly axiosError: AxiosError

  constructor(axiosError: AxiosError) {
    const status = axiosError.response?.status
    super(HttpError.resolveMessage(axiosError, status))
    this.name = 'HttpError'
    this.status = status
    this.axiosError = axiosError
  }

  /**
   * 根据 HTTP 状态码和错误码解析出用户友好的错误提示信息
   * @param axiosError - Axios 原始错误对象
   * @param status - HTTP 响应状态码
   * @returns 用户可读的错误提示字符串
   */
  private static resolveMessage(axiosError: AxiosError, status?: number): string {
    if (status !== undefined) {
      return HTTP_STATUS_MESSAGES[status] ?? `连接错误 ${status}`
    }
    if (axiosError.code === 'ECONNABORTED' || axiosError.code === 'ERR_CANCELED') {
      return '请求超时，请稍后重试'
    }
    if (axiosError.code === 'ERR_NETWORK') {
      return '网络连接异常，请检查网络'
    }
    return `请求异常: ${axiosError.code ?? 'unknown'}`
  }
}
