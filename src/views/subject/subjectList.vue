<script setup lang="ts">
import { useRouter } from 'vue-router'
import { PlusOutlined } from '@ant-design/icons-vue'
import { ref, onMounted } from 'vue'
import { message } from 'ant-design-vue'
import Subject from '@/views/subject/types/Subject'
import SubjectCard from '@/views/subject/components/subjectCard.vue'
import SubjectEditModal from '@/views/subject/components/subjectEditModal.vue'
import { bgColors } from '@/views/subject/constants/constants'

/** 路由实例 */
const router = useRouter()

/** 科目列表数据 */
const subjects = ref<Subject[]>([])

/** 列表加载状态 */
const loading = ref<boolean>(false)

/** 新增弹窗组件引用 */
const addModalRef = ref<InstanceType<typeof SubjectEditModal>>()

/**
 * 根据索引获取背景色
 * @param index - 索引值
 * @returns 背景色样式类名
 */
const getBgColor = (index: number): string => bgColors[index % bgColors.length]

/**
 * 获取科目列表数据
 */
async function getSubjectList(): Promise<void> {
  loading.value = true
  try {
    const list: Subject[] = await Subject.getList()
    subjects.value = list
  } finally {
    loading.value = false
  }
}

/**
 * 打开新增弹窗
 */
function handleAdd(): void {
  addModalRef.value?.open()
}

/**
 * 提交新增科目
 * @param name - 新增的科目名称
 */
async function handleAddSubmit(name: string): Promise<void> {
  await Subject.create(name)
  message.success('新增成功')
  addModalRef.value?.close()
  getSubjectList()
}

/**
 * 跳转至单元页
 * @param subjectId - 科目ID
 */
function goUnit(subjectId: string): void {
  router.push({
    name: 'Unit',
    params: {
      subjectId,
    },
  })
}

/** 页面加载后获取科目列表 */
onMounted(() => {
  getSubjectList()
})
</script>

<template>
  <div>
    <h2 class="text-xl text-gray-800 py-1">学科模块</h2>

    <!-- 科目列表 -->
    <div class="overflow-x-auto flex items-stretch gap-4 p-4">
      <SubjectCard
        v-for="(item, index) in subjects"
        :key="item.id"
        :subject="item"
        :bg-color="getBgColor(index)"
        @update="getSubjectList"
        @click="goUnit(item.id)"
      />

      <!-- 新增学科按钮 -->
      <div
        class="w-[12.5rem] min-h-[10rem] shrink-0 rounded-xl border-2 border-dashed border-gray-300 hover:shadow-[0_0_0.5rem_rgba(0,0,0,0.3),0_0.25rem_0.625rem_rgba(0,0,0,0.25),0_0.125rem_1rem_rgba(0,0,0,0.2)] hover:border-blue-400 transition-all cursor-pointer flex flex-col items-center justify-center p-4 bg-white"
        @click="handleAdd"
      >
        <PlusOutlined class="text-2xl !text-gray-400" />
        <span class="text-base text-gray-400 mt-4">新增学科</span>
      </div>
    </div>

    <!-- 新增学科弹窗 -->
    <SubjectEditModal
      ref="addModalRef"
      title="新增学科"
      @submit="handleAddSubmit"
    />
  </div>
</template>
