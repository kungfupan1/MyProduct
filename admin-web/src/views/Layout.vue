<template>
  <div class="min-h-screen flex">
    <!-- 侧边栏 -->
    <aside class="w-56 bg-white shadow flex-shrink-0 flex flex-col">
      <div class="p-5 border-b">
        <h1 class="font-bold text-lg text-gray-800">货盘管理</h1>
      </div>
      <nav class="flex-1 p-3 space-y-1">
        <router-link to="/" class="flex items-center gap-3 px-4 py-2.5 rounded-lg text-sm" :class="$route.path === '/' ? 'bg-indigo-50 text-indigo-700 font-medium' : 'text-gray-600 hover:bg-gray-50'">
          <span>商品管理</span>
        </router-link>
        <router-link to="/categories" class="flex items-center gap-3 px-4 py-2.5 rounded-lg text-sm" :class="$route.path === '/categories' ? 'bg-indigo-50 text-indigo-700 font-medium' : 'text-gray-600 hover:bg-gray-50'">
          <span>分类管理</span>
        </router-link>
        <router-link to="/banners" class="flex items-center gap-3 px-4 py-2.5 rounded-lg text-sm" :class="$route.path === '/banners' ? 'bg-indigo-50 text-indigo-700 font-medium' : 'text-gray-600 hover:bg-gray-50'">
          <span>橱窗管理</span>
        </router-link>
        <router-link to="/hot" class="flex items-center gap-3 px-4 py-2.5 rounded-lg text-sm" :class="$route.path === '/hot' ? 'bg-indigo-50 text-indigo-700 font-medium' : 'text-gray-600 hover:bg-gray-50'">
          <span>热卖管理</span>
        </router-link>
        <router-link to="/site-config" class="flex items-center gap-3 px-4 py-2.5 rounded-lg text-sm" :class="$route.path === '/site-config' ? 'bg-indigo-50 text-indigo-700 font-medium' : 'text-gray-600 hover:bg-gray-50'">
          <span>网站配置</span>
        </router-link>
      </nav>
      <div class="p-4 border-t">
        <button @click="logout" class="text-sm text-gray-400 hover:text-red-500">退出登录</button>
      </div>
    </aside>

    <!-- 主内容 -->
    <main class="flex-1 p-8 overflow-auto">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

function logout() {
  localStorage.removeItem('admin_token')
  router.push('/login')
}
</script>
