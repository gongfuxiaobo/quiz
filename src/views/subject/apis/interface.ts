import type { EnumStatus } from '@/types'

/** 科目接口返回数据类型 */
export interface SubjectDTO {
  /** 科目ID */
  id: string
  /** 科目名称 */
  name: string
  /** 状态 */
  status: EnumStatus
  /** 创建时间 */
  createTime: string
  /** 修改时间 */
  updateTime: string
}
