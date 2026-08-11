import { ApiResponse } from '@/apis/types/types'

/**
 * 业务逻辑错误类，封装接口返回的非200状态码的业务异常
 * @param apiResponse - 接口返回的 ApiResponse 数据
 */
export default class BusinessError<T = any> extends Error {
  readonly code: number
  readonly data: T

  constructor(apiResponse: ApiResponse<T>) {
    super(apiResponse.message || '业务错误')
    this.name = 'BusinessError'
    this.code = apiResponse.code
    this.data = apiResponse.data
  }
}
