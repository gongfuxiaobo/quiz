/** 状态枚举 */
export enum EnumStatus {
  /** 已删除 */
  Deleted = 0,
  /** 正常 */
  Normal = 1,
}

/** 分页列表数据类型 */
export interface ListData<T> {
  /** 页码 */
  pageNo: number
  /** 每页条数 */
  pageSize: number
  /** 总条数 */
  total: number
  /** 列表数据 */
  list: T[]
}
