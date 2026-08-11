import { createRouter, createWebHistory } from 'vue-router'
import type { RouteRecordRaw } from 'vue-router'
import BasicLayout from '@/layouts/BasicLayout.vue'

/** 应用路由配置 */
const routes: RouteRecordRaw[] = [
  {
    path: '/',
    component: BasicLayout,
    redirect: '/home',
    children: [
      {
        path: 'home',
        name: 'Home',
        component: () => import('@/views/home/homePage.vue'),
        meta: {
          title: '首页',
          icon: 'HomeOutlined',
        },
      },
      {
        path: 'unit/:subjectId',
        name: 'Unit',
        component: () => import('@/views/unit/unitList.vue'),
        meta: {
          title: '单元管理',
          icon: 'ApartmentOutlined',
        },
      },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
