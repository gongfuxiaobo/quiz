<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { PlusOutlined } from '@ant-design/icons-vue'
import { Modal, message } from 'ant-design-vue'

const router = useRouter()
const route = useRoute()
const subjectId = route.params.subjectId as string

interface UnitItem {
  id: string
  subjectId: string
  name: string
  description: string
  questionCount: number
  createdAt: string
}

const searchText = ref('')
const dataSource = ref<UnitItem[]>([])
const modalVisible = ref(false)
const modalTitle = ref('新增单元')
const formState = reactive({
  id: '',
  name: '',
  description: '',
})

const columns = [
  { title: '单元名称', dataIndex: 'name', key: 'name', width: 150 },
  { title: '描述', dataIndex: 'description', key: 'description', ellipsis: true },
  { title: '题目数量', dataIndex: 'questionCount', key: 'questionCount', width: 100 },
  { title: '创建时间', dataIndex: 'createdAt', key: 'createdAt', width: 160 },
  { title: '操作', key: 'action', width: 150 },
]

/** 打开新增单元弹窗 */
function openCreate() {
  modalTitle.value = '新增单元'
  formState.id = ''
  formState.name = ''
  formState.description = ''
  modalVisible.value = true
}

/**
 * 打开编辑单元弹窗
 * @param record - 需要编辑的单元数据
 */
function openEdit(record: UnitItem) {
  modalTitle.value = '编辑单元'
  formState.id = record.id
  formState.name = record.name
  formState.description = record.description
  modalVisible.value = true
}

/** 提交弹窗表单（新增或编辑单元） */
function handleOk() {
  if (!formState.name.trim()) {
    message.warning('请输入单元名称')
    return
  }
  if (formState.id) {
    const item = dataSource.value.find((i) => i.id === formState.id)
    if (item) {
      item.name = formState.name
      item.description = formState.description
      message.success('编辑成功')
    }
  } else {
    dataSource.value.push({
      id: Date.now().toString(),
      subjectId,
      name: formState.name,
      description: formState.description,
      questionCount: 0,
      createdAt: new Date().toLocaleString(),
    })
    message.success('新增成功')
  }
  modalVisible.value = false
}

/**
 * 删除指定单元
 * @param record - 需要删除的单元数据
 */
function handleDelete(record: UnitItem) {
  Modal.confirm({
    title: '确认删除',
    content: `确定要删除单元「${record.name}」吗？`,
    okType: 'danger',
    onOk() {
      dataSource.value = dataSource.value.filter((i) => i.id !== record.id)
      message.success('删除成功')
    },
  })
}

/** 返回学科列表页 */
function goBack() {
  router.push({ name: 'Subject' })
}
</script>

<template>
  <div>
    <div class="flex items-center mb-4">
      <a-button type="link" @click="goBack">&lt; 返回学科列表</a-button>
    </div>

    <div class="flex justify-between mb-4">
      <a-input-search
        v-model:value="searchText"
        placeholder="搜索单元"
        style="width: 300px"
        allow-clear
      />
      <a-button type="primary" @click="openCreate">
        <template #icon><PlusOutlined /></template>
        新增单元
      </a-button>
    </div>

    <a-table
      :columns="columns"
      :data-source="dataSource"
      :pagination="{ pageSize: 10, showTotal: (total: number) => `共 ${total} 条` }"
    >
      <template #bodyCell="{ column, record }">
        <template v-if="column.key === 'action'">
          <a-space>
            <a @click="openEdit(record)">编辑</a>
            <a class="text-red-500" @click="handleDelete(record)">删除</a>
          </a-space>
        </template>
      </template>
      <template #emptyText>
        <a-empty description="暂无单元，点击右上角新增" />
      </template>
    </a-table>

    <a-modal v-model:open="modalVisible" :title="modalTitle" @ok="handleOk">
      <a-form :label-col="{ span: 4 }" style="margin-top: 16px">
        <a-form-item label="单元名称" required>
          <a-input v-model:value="formState.name" placeholder="请输入单元名称" />
        </a-form-item>
        <a-form-item label="描述">
          <a-textarea v-model:value="formState.description" placeholder="请输入单元描述" :rows="3" />
        </a-form-item>
      </a-form>
    </a-modal>
  </div>
</template>
