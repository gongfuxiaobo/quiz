<script setup lang="ts">
import { useRouter } from 'vue-router'
import { FundOutlined, UserOutlined } from '@ant-design/icons-vue'

const router = useRouter()

/** 跳转到首页 */
function goHome() {
  router.push('/home')
}
</script>

<template>
  <div class="flex flex-col w-screen h-screen overflow-hidden">
    <!-- 顶部公共头部 -->
    <a-layout-header class="flex items-center justify-between shrink-0 h-14 !leading-[56px] px-6 !bg-[#001529]">
      <!-- 左侧: Logo + 系统名称 -->
      <div
        class="flex items-center cursor-pointer"
        @click="goHome"
      >
        <FundOutlined class="text-3xl !text-white" />
        <span class="ml-2 text-lg font-bold text-white whitespace-nowrap">题库工坊</span>
      </div>
      <!-- 右侧: 用户信息 -->
      <div class="flex items-center gap-2 text-white/80">
        <UserOutlined class="text-lg" />
        <span class="text-base">管理员</span>
      </div>
    </a-layout-header>
    <!-- 内容区 -->
    <a-layout-content class="flex-1 w-full overflow-x-hidden overflow-y-auto p-4 !bg-[#f0f2f5]">
      <router-view />
    </a-layout-content>
  </div>
</template>
