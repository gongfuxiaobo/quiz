<script setup lang="ts">
import { ref, reactive, nextTick } from 'vue'
import type { FormInstance } from 'ant-design-vue'
import type { Rule } from 'ant-design-vue/es/form'

/** 组件属性定义 */
const props = defineProps<{
  /** 弹窗标题 */
  title: string
}>()

/** 组件事件定义 */
const emit = defineEmits<{
  /** 提交事件，返回输入的科目名称，支持异步回调 */
  (e: 'submit', name: string): Promise<void> | void
}>()

/** 控制弹窗显示状态 */
const visible = ref<boolean>(false)

/** 提交按钮加载状态 */
const confirmLoading = ref<boolean>(false)

/** 表单引用 */
const formRef = ref<FormInstance>()

/** 表单数据 */
const formState = reactive<{ name: string }>({ name: '' })

/** 表单校验规则 */
const rules: Record<string, Rule[]> = {
  name: [{ required: true, message: '请输入学科名称', trigger: 'blur' }],
}

/**
 * 打开弹窗
 * @param name - 科目名称（编辑时传入，新增时不传）
 */
function open(name?: string): void {
  formState.name = name ?? ''
  visible.value = true
}

/**
 * 点击确定按钮，校验表单并触发提交
 */
async function handleOk(): Promise<void> {
  try {
    await formRef.value?.validate()
  } catch {
    return
  }
  confirmLoading.value = true
  try {
    await emit('submit', formState.name.trim())
  } finally {
    confirmLoading.value = false
  }
}

/**
 * 关闭弹窗
 */
function close(): void {
  visible.value = false
  formState.name = ''
  nextTick(() => {
    formRef.value?.clearValidate()
  })
}

/** 暴露方法供父组件调用 */
defineExpose({ open, close })
</script>

<template>
  <a-modal
    v-model:open="visible"
    :title="title"
    :confirm-loading="confirmLoading"
    @ok="handleOk"
    @cancel="close"
  >
    <a-form
      ref="formRef"
      :model="formState"
      :rules="rules"
    >
      <a-form-item
        label="学科名称"
        name="name"
      >
        <a-input
          v-model:value="formState.name"
          placeholder="请输入学科名称"
          :maxlength="32"
        />
      </a-form-item>
    </a-form>
  </a-modal>
</template>
