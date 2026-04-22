<script setup lang="ts">
import { ref } from 'vue'
import { PlusOutlined, SearchOutlined } from '@ant-design/icons-vue'

const searchText = ref('')
const dataSource = ref([])

const columns = [
  { title: '题目内容', dataIndex: 'content', key: 'content', ellipsis: true },
  { title: '题型', dataIndex: 'type', key: 'type', width: 100 },
  { title: '学科', dataIndex: 'subject', key: 'subject', width: 100 },
  { title: '难度', dataIndex: 'difficulty', key: 'difficulty', width: 80 },
  { title: '创建时间', dataIndex: 'createdAt', key: 'createdAt', width: 160 },
  { title: '操作', key: 'action', width: 150 },
]
</script>

<template>
  <div>
    <div class="flex justify-between mb-4">
      <a-space>
        <a-input-search
          v-model:value="searchText"
          placeholder="搜索题目"
          style="width: 300px"
          allow-clear
        />
        <a-select placeholder="题型" style="width: 120px" allow-clear>
          <a-select-option value="single">单选题</a-select-option>
          <a-select-option value="multiple">多选题</a-select-option>
          <a-select-option value="judge">判断题</a-select-option>
          <a-select-option value="fill">填空题</a-select-option>
          <a-select-option value="essay">简答题</a-select-option>
        </a-select>
        <a-select placeholder="难度" style="width: 100px" allow-clear>
          <a-select-option value="easy">简单</a-select-option>
          <a-select-option value="medium">中等</a-select-option>
          <a-select-option value="hard">困难</a-select-option>
        </a-select>
      </a-space>
      <a-button type="primary">
        <template #icon><PlusOutlined /></template>
        添加题目
      </a-button>
    </div>

    <a-table
      :columns="columns"
      :data-source="dataSource"
      :pagination="{ pageSize: 10, showTotal: (total: number) => `共 ${total} 条` }"
    >
      <template #bodyCell="{ column }">
        <template v-if="column.key === 'action'">
          <a-space>
            <a>编辑</a>
            <a>删除</a>
          </a-space>
        </template>
      </template>
      <template #emptyText>
        <a-empty description="暂无题目，点击右上角添加" />
      </template>
    </a-table>
  </div>
</template>
