<script setup lang="ts">
import { PlusOutlined } from '@ant-design/icons-vue'
const bgColors = [
  'bg-blue-500',
  'bg-green-500',
  'bg-amber-500',
  'bg-red-500',
  'bg-purple-500',
  'bg-teal-500',
  'bg-pink-500',
  'bg-indigo-500',
  'bg-orange-500',
  'bg-cyan-500',
]

const subjects = [
  { title: '生理', count: 3 },
  { title: '解剖', count: 5 },
  { title: '病理', count: 6 },
  { title: '中医', count: 1 },
  { title: '学科5', count: 0 },
  { title: '学科6', count: 0 },
  { title: '学科7', count: 0 },
  { title: '学科8', count: 0 },
  { title: '学科9', count: 0 },
  { title: '学科10', count: 0 },
]

const getBgColor = (index: number) => bgColors[index % bgColors.length]
</script>

<template>
  <div>
    <h2 class="text-xl font-semibold mb-6 text-gray-800">学科模块</h2>

    <!-- 横向自适应滚动容器 -->
    <div class="overflow-x-auto flex items-stretch gap-4 py-3">
      <div
        v-for="(item, index) in subjects"
        :key="item.title"
        class="w-[12.5rem] min-h-[10rem] shrink-0 rounded-xl border border-gray-200 hover:shadow-[0_0_0.5rem_rgba(0,0,0,0.15),0_0.25rem_0.625rem_rgba(0,0,0,0.1)] transition-shadow cursor-pointer flex flex-col items-center justify-center p-4"
        :class="getBgColor(index)"
      >
        <div class="rounded-full flex items-center justify-center text-white text-2xl font-bold">
          {{ item.title }}
        </div>
        <span class="text-base text-white mt-4">{{ item.count }} 个单元</span>
      </div>

      <!-- 新增学科 -->
      <div
        class="w-[12.5rem] min-h-[10rem] shrink-0 rounded-xl border-2 border-dashed border-gray-300 hover:shadow-[0_0_0.5rem_rgba(0,0,0,0.15),0_0.25rem_0.625rem_rgba(0,0,0,0.1)] hover:border-blue-400 transition-all cursor-pointer flex flex-col items-center justify-center p-4 bg-white"
      >
        <PlusOutlined class="text-2xl text-gray-400" />
        <span class="text-base text-gray-400 mt-2">新增学科</span>
      </div>
    </div>
  </div>
</template>
