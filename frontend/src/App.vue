<template>
  <div class="min-h-screen flex flex-col">
    <!-- 导航栏 -->
    <nav class="bg-white shadow-sm sticky top-0 z-50">
      <div class="max-w-7xl mx-auto px-4 h-14 flex items-center justify-between">
        <router-link to="/" class="text-xl font-bold text-blue-600">货盘网站</router-link>
        <div class="flex items-center gap-4">
          <router-link to="/" class="text-gray-600 hover:text-blue-600">首页</router-link>
          <template v-if="userStore.isLoggedIn">
            <router-link to="/favorites" class="text-gray-600 hover:text-blue-600">收藏</router-link>
            <router-link v-if="userStore.isAdmin" to="/admin" class="text-gray-600 hover:text-blue-600">管理后台</router-link>
            <button @click="userStore.logout()" class="text-gray-400 hover:text-red-500 text-sm">退出</button>
          </template>
          <template v-else>
            <router-link to="/login" class="text-gray-600 hover:text-blue-600">登录</router-link>
          </template>
        </div>
      </div>
    </nav>

    <!-- 主内容 -->
    <main class="flex-1">
      <router-view />
    </main>

    <!-- 底部 -->
    <footer class="bg-gray-800 text-gray-400 text-center py-4 text-sm">
      © 2025 货盘网站
    </footer>
  </div>
</template>

<script setup>
import { useUserStore } from './stores/user'

const userStore = useUserStore()
userStore.loadFromStorage()
</script>
