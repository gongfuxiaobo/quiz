<script setup lang="ts">
import { ref } from 'vue'
import { message, Modal } from 'ant-design-vue'
import { EditOutlined, DeleteOutlined } from '@ant-design/icons-vue'
import Subject from '@/views/subject/types/Subject'
import SubjectEditModal from '@/views/subject/components/subjectEditModal.vue'

/** 组件属性定义 */
const props = defineProps<{
  /** 科目数据 */
  subject: Subject
  /** 背景色样式类名 */
  bgColor: string
}>()

/** 组件事件定义 */
const emit = defineEmits<{
  /** 科目更新事件 */
  (e: 'update'): void
}>()

/** 编辑弹窗组件引用 */
const editModalRef = ref<InstanceType<typeof SubjectEditModal>>()

/**
 * 打开编辑弹窗
 */
function handleEdit(): void {
  editModalRef.value?.open(props.subject.name)
}

/**
 * 提交编辑科目
 * @param name - 修改后的科目名称
 */
async function handleEditSubmit(name: string): Promise<void> {
  await props.subject.update(name)
  message.success('编辑成功')
  editModalRef.value?.close()
  emit('update')
}

/**
 * 删除科目（二次确认）
 */
function handleDelete(): void {
  Modal.confirm({
    title: '确认删除',
    content: `确定要删除科目「${props.subject.name}」吗？`,
    onOk: async () => {
      await props.subject.delete()
      message.success('删除成功')
      emit('update')
    },
  })
}
</script>

<template>
  <div
    class="w-[12.5rem] min-h-[10rem] shrink-0 rounded-xl hover:shadow-[0_0_0.5rem_rgba(0,0,0,0.3),0_0.25rem_0.625rem_rgba(0,0,0,0.25),0_0.125rem_1rem_rgba(0,0,0,0.2)] transition-all cursor-pointer flex flex-col items-center justify-center p-4 relative group"
    :class="bgColor"
  >
    <!-- 操作按钮（hover 时显示） -->
    <div class="absolute top-4 right-4 hidden group-hover:flex gap-4">
      <EditOutlined
        class="text-white! text-base hover:text-yellow-500!"
        @click.stop="handleEdit"
      />
      <DeleteOutlined
        class="text-white! text-base hover:text-red-500!"
        @click.stop="handleDelete"
      />
    </div>

    <!-- 科目名称 -->
    <div class="rounded-full flex items-center justify-center text-white text-2xl font-bold">
      {{ subject.name }}
    </div>

    <!-- 编辑弹窗 -->
    <SubjectEditModal
      ref="editModalRef"
      title="编辑学科"
      @submit="handleEditSubmit"
    />
  </div>
</template>
