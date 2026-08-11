import { GET, POST, PUT, DELETE } from '@/apis/index'
import type { SubjectDTO } from '@/views/subject/apis/interface'

/** 获取科目列表 */
export async function getListApi(): Promise<SubjectDTO[]> {
  const res = await GET<SubjectDTO[]>('/subject/list')
  return res.data ?? []
}

/**
 * 新增科目
 * @param name 科目名称
 */
export async function createApi(name: string): Promise<void> {
  await POST('/subject/create', { name })
}

/**
 * 编辑科目
 * @param id 科目ID
 * @param name 科目名称
 */
export async function updateApi(id: string, name: string): Promise<void> {
  await PUT('/subject/update', { id, name })
}

/**
 * 删除科目
 * @param id 科目ID
 */
export async function deleteApi(id: string): Promise<void> {
  await DELETE('/subject/delete', { id })
}
