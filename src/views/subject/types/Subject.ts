import { getListApi, createApi, updateApi, deleteApi } from '@/views/subject/apis/subject'
import type { SubjectDTO } from '@/views/subject/apis/interface'
import { EnumStatus } from '@/types'

/** 科目类型 */
export default class Subject {
  /** 科目ID（不可编辑） */
  readonly id: string
  /** 科目名称 */
  name: string
  /** 状态 */
  status: EnumStatus
  /** 创建时间 */
  createTime: string
  /** 修改时间 */
  updateTime: string

  /**
   * 构造函数
   * @param data 初始化数据
   */
  constructor(data: SubjectDTO) {
    this.id = data.id
    this.name = data.name
    this.status = data.status
    this.createTime = data.createTime
    this.updateTime = data.updateTime
  }

  /**
   * 获取科目列表
   * @returns 科目列表
   */
  static async getList(): Promise<Subject[]> {
    const data = await getListApi()
    const list = data.map((item: SubjectDTO) => new Subject(item))
    return list
  }

  /**
   * 新增科目
   * @param name 科目名称
   */
  static async create(name: string): Promise<void> {
    await createApi(name)
  }

  /**
   * 编辑科目
   * @param name 科目名称
   */
  async update(name: string): Promise<void> {
    await updateApi(this.id, name)
  }

  /**
   * 删除科目
   */
  async delete(): Promise<void> {
    await deleteApi(this.id)
  }
}
